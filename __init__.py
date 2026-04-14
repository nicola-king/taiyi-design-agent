# 太一 Design Agent 全域自进化智能体

> **版本**: v5.0 (全域自进化版)  
> **创建时间**: 2026-04-15  
> **作者**: 太一 AGI

"""
太一 Design Agent 全域自进化智能体

融合 3 个设计类 Agent:
1. visual-designer - 图表生成 + 信息卡片
2. art-director - 艺术指导 + 质量把控
3. taiyi-design-system - 组件库 + 设计令牌

互联网穿透式学习:
- 知名博主 (知乎/小红书/Twitter/Dribbble)
- 专业博客 (Smashing Magazine/CSS-Tricks/设计癖)
- 设计网站 (Dribbble/Behance/Pinterest)
- 设计系统 (Apple/Material/Carbon/Ant Design)
"""

from .core import DesignAgent, LearningEngine, EvolutionEngine, ApplicationEngine

__version__ = "5.0.0"
__all__ = [
    "DesignAgent",
    "LearningEngine",
    "EvolutionEngine",
    "ApplicationEngine"
]
