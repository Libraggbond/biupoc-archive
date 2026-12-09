---
title: Cloudlog 存在前台未授权SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: magicbug
product: Cloudlog
published: '2024-10-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LrXQ2PRxUj22HIUTlSGlvHd3HUPuQHbN1sy4gQS2ALeosUtqKhKfwLg73wdwJLGESlDCBKBVu9NsoQOfJ8q0XRhUU6IioZhl
references:
- https://ddpoc.com/DVB-2024-8320.html
- https://ddpoc.com/DVB-2025-8956.html
- https://ddpoc.com/DVB-2025-8964.html
- https://ddpoc.com/DVB-2025-8983.html
- https://ddpoc.com/DVB-2024-8602.html
- https://cn-sec.com/archives/3286234.html
- https://www.ddpoc.com/DVB-2024-8320.html
- https://www.ddpoc.com/DVB-2025-8956.html
- https://www.ddpoc.com/DVB-2025-8964.html
- https://www.ddpoc.com/DVB-2025-8983.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9Frequest_form%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3delete_oqrs_line%E6%9C%AA%E6%8E%88%E6%9D%83SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# Cloudlog 存在前台未授权SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LrXQ2PRxUj22HIUTlSGlvHd3HUPuQHbN1sy4gQS2ALeosUtqKhKfwLg73wdwJLGESlDCBKBVu9NsoQOfJ8q0XRhUU6IioZhl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Cloudlog
- **收录日期**：2024-10-15
- **PoC 状态**：Not yet public

## 描述

Cloudlog 是一个自托管的 PHP应用程序，可让您在任何地方记录您的业余无线电联系人。使用PHP和MySQL构建的基于Web的业余无线电记录应用程序支持从HF到微波的一般站记录任务.Cloudlog存在前台未授权SQL注入漏洞攻击者可获取数据库敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2024-8320.html
- https://ddpoc.com/DVB-2025-8956.html
- https://ddpoc.com/DVB-2025-8964.html
- https://ddpoc.com/DVB-2025-8983.html
- https://ddpoc.com/DVB-2024-8602.html
- https://cn-sec.com/archives/3286234.html
- https://www.ddpoc.com/DVB-2024-8320.html
- https://www.ddpoc.com/DVB-2025-8956.html
- https://www.ddpoc.com/DVB-2025-8964.html
- https://www.ddpoc.com/DVB-2025-8983.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9Frequest_form%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3delete_oqrs_line%E6%9C%AA%E6%8E%88%E6%9D%83SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
