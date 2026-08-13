import importlib.util
import contextlib
import io
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_project_delivery.py"
SPEC = importlib.util.spec_from_file_location("validate_project_delivery", SCRIPT)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class SkillValidationTests(unittest.TestCase):
    def validate_text(self, text, mode):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "document.md"
            path.write_text(text, encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                return VALIDATOR.analyze_doc(path, mode)

    def test_current_skill_structure_passes(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(VALIDATOR.validate_skill(ROOT), 0)

    def test_keyword_only_documents_fail_all_modes(self):
        cases = {
            "pure-business": "# 空文档\n\n业务 角色 功能 流程 约束",
            "hybrid": "# 空文档\n\n业务 角色 功能 流程 验收 非功能",
            "technical": "# 空文档\n\n需求溯源 架构 模块 流程 风险 PRD",
            "project-understanding": "# 空文档\n\n读取范围 项目画像 可复用 目标差异 代码证据 已闭环",
            "task-trace": "# 空文档\n\n任务目标 当前批次 允许范围 禁止范围 修改文件 方案 链路 测试 风险 非本批次",
        }
        for mode, text in cases.items():
            with self.subTest(mode=mode):
                self.assertEqual(self.validate_text(text, mode), 1)

    def test_substantive_pure_business_document_passes(self):
        text = """# 售后申请业务需求

## 业务背景与目标
购买者需要在订单完成后提交售后申请，并能持续看到处理进度。目标是减少人工沟通和重复登记。

## 用户角色与权限
购买者可以创建和查看本人申请；客服可以受理、补充说明和给出处理结果；主管可以处理升级事项。

## 功能需求
购买者选择订单、填写原因并提交。系统展示申请编号、当前状态、处理人和更新时间，并避免重复提交。

## 业务流程与异常场景
提交后进入待受理状态。资料不足时退回补充，符合条件时进入处理中，完成后展示结果。订单无效时明确提示原因。

## 业务约束与验收
同一订单的同一商品不能同时存在两条处理中申请。各角色只能执行被授权的操作。正常、退回和拒绝场景都应有可观察结果。

## 待确认问题
退款到账时限由财务规则决定，目前需要业务负责人确认。
"""
        self.assertEqual(self.validate_text(text, "pure-business"), 0)

    def test_unresolved_template_placeholder_fails(self):
        text = """# 技术评审

## 评审范围与需求溯源
来源：PRD-001，覆盖售后提交与状态查询。

## 架构设计
沿用现有分层，复用统一鉴权和错误处理。

## 模块职责与边界
[模块名] 负责接收请求，业务层负责校验状态，存储层负责持久化。

## 核心流程与接口
请求经过权限校验和业务校验后写入记录，并返回可追踪编号。

## 发布与回滚
采用兼容发布；异常时回滚应用版本并停用新入口。

## 风险与应对
重复提交可能产生重复记录，通过业务唯一约束和重复操作检查降低风险。
"""
        self.assertEqual(self.validate_text(text, "technical"), 1)

    def test_substantive_project_understanding_passes(self):
        text = """# DeskOps 项目理解报告

## 1. 读取范围
只读检查说明文档、依赖清单、服务入口、页面脚本、样式和样例数据，不修改项目文件。

## 2. 项目画像
项目是本地工单看板，使用单进程服务和文件持久化。页面包含状态筛选、泳道和状态选择器，服务提供查询与状态更新入口。

## 3. 可复用内容
可以复用现有卡片、泳道、状态选择器、请求封装和服务端状态校验，不需要引入新的框架或存储。

## 4. 目标差异
本次只补齐等待反馈状态在契约、页面和测试中的一致性，不增加通知、登录、数据库或拖拽能力。

## 5. 证据与闭环
项目结构来自文档证据和代码证据，闭环状态为已闭环。通知需求仅为推断，闭环状态为待确认且不属于本批次。
"""
        self.assertEqual(self.validate_text(text, "project-understanding"), 0)

    def test_project_understanding_without_evidence_labels_fails(self):
        text = """# 项目理解报告

## 1. 读取范围
检查说明文档、依赖清单、服务入口和页面实现，不修改文件。

## 2. 项目画像
这是一个工单看板，支持列表、筛选和状态更新，使用本地文件保存数据。

## 3. 可复用内容
复用现有页面组件、请求封装、状态校验和错误处理，保持原有结构。

## 4. 目标差异
只补齐新的状态链路，不增加通知、登录、数据库和拖拽功能。

## 5. 结论
现有项目可以支持目标改动，后续按照当前结构完成实现和测试。
"""
        self.assertEqual(self.validate_text(text, "project-understanding"), 1)

    def test_substantive_task_trace_passes(self):
        text = """# 增加等待反馈状态

## 1. 任务目标
补齐等待反馈状态，使页面、接口、数据和测试保持一致。

## 2. 当前批次
本批次只处理状态闭环，不扩展其他工单能力。

## 3. 允许修改范围
允许修改服务、页面脚本、样式、测试和本任务追踪文档。

## 4. 禁止修改范围
不修改登录、通知、数据库迁移、拖拽排序和其他无关功能。

## 5. 计划修改文件
服务文件增加状态校验，页面文件增加筛选和泳道，测试文件固化契约。

## 6. 解决方案
复用既有状态模型，只把等待反馈加入统一枚举、筛选和看板渲染。

## 7. 前后端链路
页面提交状态，服务校验后写入本地数据，再返回工单并刷新泳道。

## 8. 数据库、第三方、配置影响
不涉及数据库、第三方服务和生产配置，继续使用本地文件存储。

## 9. 本地开发临时放宽项
没有临时开关、模拟鉴权或放宽校验项。

## 10. 上线前必须纠正项
多人使用前需要补充并发、审计、备份和权限设计，本地实验不声明生产就绪。

## 11. 自测命令和结果
执行单元测试和接口验证，测试通过；浏览器状态切换通过。证据来源为运行证据，闭环状态为已闭环。

## 12. 未覆盖风险
本地文件并发写入可能覆盖，当前闭环状态为未验证，不属于单用户实验声明。

## 13. 非本批次发现问题登记
通知提醒仅登记为范围外事项，不插入当前批次。
"""
        self.assertEqual(self.validate_text(text, "task-trace"), 0)


if __name__ == "__main__":
    unittest.main()
