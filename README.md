# 每日英语单词推送系统

一个自动化的英语单词学习系统，通过飞书每日定时推送英语单词，帮助用户持续学习。

## 功能特点

- ✅ 每日自动推送精选英语单词
- ✅ 包含单词音标、释义、例句和翻译
- ✅ 可自定义推送时间
- ✅ 使用飞书卡片消息，界面美观
- ✅ 基于日期的随机单词，确保每天推送内容固定
- ✅ 支持 GitHub Actions 自动推送（推荐，零成本）
- ✅ 支持本地守护进程模式
- ✅ 支持测试模式，方便调试

## 部署方式

本项目提供两种部署方式，选择适合你的方案：

### 🌟 方式一：GitHub Actions（推荐）

**优势：**
- ✅ 完全免费
- ✅ 零运维，不需要服务器
- ✅ 稳定可靠，24小时运行
- ✅ 日志透明，可查看每次推送记录

**适用场景：**
- 想要零成本解决方案
- 不想维护服务器
- 希望稳定可靠

**快速开始：** 查看 [GitHub Actions 部署指南](GITHUB_ACTIONS_DEPLOY.md)

### 💻 方式二：本地部署

**优势：**
- ✅ 完全控制
- ✅ 数据本地化

**局限性：**
- ❌ 需要电脑持续运行
- ❌ 关机后推送停止

**适用场景：**
- 有持续运行的设备
- 需要本地数据处理

**快速开始：** 继续阅读下面的本地部署步骤

## 系统要求

- Python 3.7+
- 飞书企业账号

## 本地部署步骤

### 1. 安装依赖

```bash
# 使用自动安装脚本（推荐）
python install.py

# 或手动安装
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env` 并填写配置：

```bash
# 飞书应用配置
FEISHU_APP_ID=cli_xxxxxxxxxxxxxxxx
FEISHU_APP_SECRET=xxxxxxxxxxxxxxxxxxxx
FEISHU_USER_OPEN_ID=ou_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# 消息推送配置
PUSH_TIME=09:00

# 单词数据源配置
WORDS_SOURCE=local
```

**配置说明：**
- `FEISHU_APP_ID`: 飞书应用的 App ID
- `FEISHU_APP_SECRET`: 飞书应用的 App Secret
- `FEISHU_USER_OPEN_ID`: 接收消息的飞书用户 Open ID
- `PUSH_TIME`: 每日推送时间，格式为 `HH:MM`（如 09:00 表示早上9点）
- `WORDS_SOURCE`: 单词数据源，目前仅支持 `local`

### 3. 配置飞书应用

#### 3.1 创建飞书应用

1. 访问 [飞书开放平台](https://open.feishu.cn/)
2. 登录并进入「开发者后台」
3. 点击「创建企业自建应用」
4. 填写应用名称（如：英语单词学习）
5. 创建完成后，进入应用详情页

#### 3.2 获取应用凭证

在应用详情页中获取：
- **App ID**: 应用的唯一标识
- **App Secret**: 应用的密钥

#### 3.3 开通消息权限

1. 进入应用详情页的「权限管理」
2. 搜索并申请以下权限：
   - `im:message` (发送消息)
   - `im:message:send_as_bot` (以机器人身份发送消息)
3. 提交申请并等待审核通过

#### 3.4 获取用户 Open ID

方法一：通过飞书开发者工具
1. 在飞书中打开「开发者工具」
2. 选择「API Explorer」
3. 调用 `getBotInfo` 接口获取机器人的信息

方法二：通过代码获取（需要用户的手机号或邮箱）
```python
from lark_oapi.api.user.v1 import GetUserRequest

# 使用用户的手机号或邮箱查询
```

### 4. 测试运行

```bash
# 立即测试发送一次
python main.py --test
```

如果配置正确，你应该能在飞书中收到一条卡片消息。

### 5. 启动定时推送

```bash
# 启动定时推送服务
python main.py --daemon
```

程序会每天在指定时间自动推送单词。按 `Ctrl+C` 可以停止服务。

**注意：** 本地部署需要电脑持续运行才能自动推送。如果希望完全自动化且零成本，强烈推荐使用 [GitHub Actions 部署方式](GITHUB_ACTIONS_DEPLOY.md)。

## 使用方法

### 运行程序

#### 1. 交互式运行

```bash
python main.py
```

程序会显示菜单，你可以选择：
1. 立即执行一次推送（测试）
2. 启动定时推送服务
3. 退出

#### 2. 测试模式（立即推送一次）

```bash
python main.py --test
```

用于测试配置是否正确，会立即发送一次消息。

#### 3. 守护进程模式（定时推送）

```bash
python main.py --daemon
```

启动后台定时任务，每天在指定时间自动推送。按 `Ctrl+C` 可以停止服务。

## 项目结构

```
English_words_push/
├── main.py                      # 主程序入口
├── word_data_source.py          # 英语单词数据源模块
├── feishu_sender.py             # 飞书消息发送模块
├── scheduler.py                 # 定时任务调度模块
├── github_action_runner.py      # GitHub Actions专用脚本
├── install.py                   # 自动安装脚本
├── requirements.txt             # 项目依赖
├── .env                         # 环境变量配置（不提交到git）
├── .env.example                 # 环境变量配置示例
├── .github/workflows/           # GitHub Actions工作流
│   └── daily-push.yml
├── README.md                    # 项目说明文档
├── QUICKSTART.md                # 快速开始指南
└── GITHUB_ACTIONS_DEPLOY.md     # GitHub Actions部署指南
```

## 自定义词库

### 添加新单词

编辑 `word_data_source.py` 文件，在 `words` 列表中添加新单词：

```python
{
    "word": "vocabulary",           # 单词
    "phonetic": "/vəˈkæbjələri/",   # 音标
    "meaning": "词汇；词汇量",       # 中文释义
    "example": "She has a large vocabulary.",  # 例句
    "translation": "她的词汇量很大。",         # 例句翻译
    "level": "中级"                  # 难度级别：初级/中级/高级
}
```

### 扩展数据源

如果需要从外部文件或数据库加载单词，可以修改 `_load_words()` 方法：

```python
def _load_words(self) -> List[Dict]:
    # 从JSON文件加载
    with open('words.json', 'r', encoding='utf-8') as f:
        return json.load(f)
    
    # 或从数据库加载
    # ...
```

## 常见问题

### 1. 收不到消息怎么办？

检查以下内容：
- ✅ 飞书应用的权限是否已开通并审核通过
- ✅ Open ID 是否正确
- ✅ 网络连接是否正常
- ✅ 查看控制台输出的错误信息

### 2. 如何修改推送时间？

编辑 `.env` 文件中的 `PUSH_TIME` 配置：

```bash
PUSH_TIME=08:30  # 改为早上8:30推送
```

### 3. 如何同时推送给多个用户？

可以修改 `push_daily_words()` 函数，支持多个 Open ID：

```python
user_open_ids = [
    "ou_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_1",
    "ou_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_2",
]

for user_open_id in user_open_ids:
    sender = FeishuSender(app_id, app_secret, user_open_id)
    sender.send_words_card(words)
```

### 4. 如何在服务器上长期运行？

#### 使用 systemd（Linux）

创建服务文件 `/etc/systemd/system/english-words.service`：

```ini
[Unit]
Description=English Words Push Service
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/path/to/English_words_push
ExecStart=/usr/bin/python3 /path/to/English_words_push/main.py --daemon
Restart=always

[Install]
WantedBy=multi-user.target
```

启用并启动服务：

```bash
sudo systemctl enable english-words
sudo systemctl start english-words
sudo systemctl status english-words
```

#### 使用 nohup（简单方式）

```bash
nohup python main.py --daemon > app.log 2>&1 &
```

## 开发计划

- [ ] 支持从单词书文件导入词库
- [ ] 添加单词复习功能
- [ ] 支持用户订阅不同难度的单词
- [ ] 添加学习进度统计
- [ ] 支持群聊推送
- [ ] Web管理界面

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 联系方式

如有问题或建议，请提交 Issue。
