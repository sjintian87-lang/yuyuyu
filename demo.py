"""
演示脚本 - 展示智能学习助手的各项功能
"""

import sys
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

from learning_assistant import LearningAssistant

def demo():
    """演示所有功能"""
    print("=" * 80)
    print("智学编程 - 智能学习助手功能演示")
    print("=" * 80)

    # 创建学习助手实例
    assistant = LearningAssistant("演示用户")

    # 模拟一些学习记录
    print("\n【初始化学习记录】")
    assistant.practice_records = [
        {"topic": "数组", "score": 95, "passed": 3, "total": 3, "timestamp": "2026-05-20 10:00"},
        {"topic": "数组", "score": 92, "passed": 3, "total": 3, "timestamp": "2026-05-21 14:30"},
        {"topic": "链表", "score": 50, "passed": 1, "total": 2, "timestamp": "2026-05-22 09:15"},
        {"topic": "链表", "score": 55, "passed": 2, "total": 3, "timestamp": "2026-05-23 16:45"},
        {"topic": "栈和队列", "score": 70, "passed": 2, "total": 3, "timestamp": "2026-05-24 11:20"},
        {"topic": "栈和队列", "score": 75, "passed": 3, "total": 3, "timestamp": "2026-05-25 15:00"},
        {"topic": "排序算法", "score": 60, "passed": 2, "total": 3, "timestamp": "2026-05-26 10:30"},
    ]

    # 更新掌握度
    assistant.mastery_level = {
        "数组": 0.95,
        "链表": 0.50,
        "栈和队列": 0.70,
        "树": 0.10,
        "排序算法": 0.60,
        "搜索算法": 0.40,
        "动态规划": 0.0
    }

    print("已加载模拟学习记录\n")

    # 功能1: 个性化讲解
    print("\n" + "=" * 80)
    print("【功能演示1】个性化讲解 - 数组")
    print("=" * 80)
    explanation = assistant.personalized_explain("数组", "索引访问")
    print(explanation)

    input("\n按回车继续...")

    # 功能2: 练习生成
    print("\n" + "=" * 80)
    print("【功能演示2】练习生成 - 动态规划")
    print("=" * 80)
    practice = assistant.generate_practice("动态规划")

    if "error" not in practice:
        print(f"\n{'='*70}")
        print(f"  练习题: {practice['question']['title']}")
        print(f"  难度: {'⭐' * practice['difficulty']}")
        print(f"  类型: {practice['type']}")
        print(f"  建议时间: {practice['time_limit']}分钟")
        print(f"{'='*70}")
        print(f"\n【题目描述】")
        print(f"  {practice['question']['description']}")
        print(f"\n【输入示例】")
        print(f"  {practice['question']['input_example']}")
        print(f"\n【输出示例】")
        print(f"  {practice['question']['output_example']}")
        print("\n【提示】")
        for hint in practice['hints']:
            print(f"  {hint}")

    input("\n按回车继续...")

    # 功能3: 提交练习并获取反馈
    print("\n" + "=" * 80)
    print("【功能演示3】练习提交与反馈 - 模拟高分情况")
    print("=" * 80)
    test_results = [
        {"passed": True, "reason": "基础测试通过"},
        {"passed": True, "reason": "边界测试通过"},
        {"passed": True, "reason": "进阶测试通过"}
    ]
    result = assistant.submit_practice("数组", "# 示例代码", test_results)
    print(result['feedback'])

    input("\n按回车继续...")

    print("\n" + "=" * 80)
    print("【功能演示3-2】练习提交与反馈 - 模拟低分情况")
    print("=" * 80)
    test_results2 = [
        {"passed": True, "reason": "基础测试通过"},
        {"passed": False, "reason": "边界条件未处理"},
        {"passed": False, "reason": "算法效率不达标"}
    ]
    result2 = assistant.submit_practice("动态规划", "# 示例代码", test_results2)
    print(result2['feedback'])

    input("\n按回车继续...")

    # 功能4: 知识可视化
    print("\n" + "=" * 80)
    print("【功能演示4】知识图谱")
    print("=" * 80)
    visualization = assistant.visualize_knowledge()
    print(visualization)

    input("\n按回车继续...")

    # 功能5: 诊断薄弱点
    print("\n" + "=" * 80)
    print("【功能演示5】薄弱点诊断")
    print("=" * 80)
    diagnosis = assistant.diagnose_weakness()
    print(f"\n{'='*70}")
    print("  学习诊断报告")
    print(f"{'='*70}")
    print(f"\n【总体情况】")
    print(f"  {diagnosis['summary']}")

    if diagnosis['weaknesses']:
        print(f"\n【薄弱点】")
        for w in diagnosis['weaknesses']:
            print(f"  ⚠ {w['topic']}: 平均分 {w['avg_score']:.1f}分 ({w['trend']})")

    if diagnosis['strengths']:
        print(f"\n【优势项】")
        for s in diagnosis['strengths']:
            print(f"  ✓ {s['topic']}: 平均分 {s['avg_score']:.1f}分")

    print(f"\n【建议】")
    for rec in diagnosis['recommendations']:
        print(f"  {rec}")

    input("\n按回车继续...")

    # 功能6: 学习计划
    print("\n" + "=" * 80)
    print("【功能演示6】7天学习计划")
    print("=" * 80)
    plan = assistant.get_study_plan(7)
    print(plan)

    print("\n" + "=" * 80)
    print("演示结束！感谢使用智学编程智能学习助手")
    print("=" * 80)

if __name__ == "__main__":
    demo()
