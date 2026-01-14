# 小米MIMO ChatBot 使用文档

## 概述

基于 Streamlit 框架与小米 MIMO API 开发的轻量级 Web 聊天机器人，采用强人格 Prompt 工程，机器人以鲁迅，王小波，张爱玲风格回复。支持实时对话、历史消息展示和异常处理。


### 界面展示
<p align="center">
  <img src="鲁迅.png" width="500" alt="鲁迅如何看待内卷">
</p>
<p align="center">鲁迅如何看待内卷主界面</p>

<p align="center">
  <img src="王小波.png" width="700" alt="鲁迅如何看待内卷">
</p>
<p align="center">王小波如何看待内卷主界面</p>

## 环境要求

- Python：3.8+
- 依赖：openai ≥ 1.30.0, streamlit ≥ 1.32.0

## 安装部署

1. 保存代码至本地（核心文件：Chatbot.py）
2. 安装依赖：`pip install -U openai streamlit`

## 快速使用

1. 启动应用：`streamlit run Chatbot.py`
2. 访问：http://localhost:8501
3. 配置 API Key：在侧边栏输入小米 MIMO API Key
4. 可选：修改系统提示词（默认鲁迅风格）
5. 开始对话

## 核心功能

- Web 界面实时对话（鲁迅风格回复）
- 强人格 Prompt 工程：默认模仿鲁迅语言风格（冷峻、讽刺、短句等）
- 可自定义系统提示词
- 会话历史自动保存（仅用户消息）
- 安全 API Key 输入
- 异常处理（网络、密钥、限流等）
- 重置会话功能

## 常见问题排查

### 网络连接失败
- 关闭 VPN，使用国内网络
- 检查 DNS：`nslookup api.xiaomimimo.com`

### API 密钥无效
- 检查密钥完整性
- 确认密钥在平台上启用

### 调用频率超限
- 等待 5-10 分钟
- 检查免费额度

### Streamlit 邮箱提示
- 按 Enter 跳过

## 注意事项

- 默认系统提示词模仿鲁迅风格，可在侧边栏修改
- 测试密钥仅用于开发，勿用于商业
- 勿硬编码 API Key
- 聊天历史仅限当前会话
- 遵守小米 MIMO 服务条款

## 补充说明

- 官方文档：[小米 MIMO](https://platform.xiaomimimo.com/docs), [Streamlit](https://docs.streamlit.io/)
- 扩展建议：持久化存储、参数配置、流式响应
- 本项目仅供学习使用
