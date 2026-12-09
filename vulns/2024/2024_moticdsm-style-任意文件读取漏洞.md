---
title: MoticDSM style 任意文件读取漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: xiamen-motic
product: MoticDSM
published: '2024-08-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F7NnAs4QIE7Pa8U0kb53ygovuJO4uXW_6Kn3twSMGjxBRE-S1fP8lmpUJqBv44IGX2IT6h-ZtM3q84ElZIbk76Io
references:
- https://s4e.io/tools/moticdsm-arbitrary-file-read
- https://ddpoc.com/DVB-2024-7938.html
- https://axsec.blog.csdn.net/article/details/141219553
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://www.6cloudtech.com/portal/article/index/id/1325.html
- http://16hangbo.com/jsrz/956.html
- https://zhuanlan.zhihu.com/p/4249525215
- https://t.me/s/djidks
- https://blog.csdn.net/qq_41904294/article/month/2024/08/02
---

# MoticDSM style 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F7NnAs4QIE7Pa8U0kb53ygovuJO4uXW_6Kn3twSMGjxBRE-S1fP8lmpUJqBv44IGX2IT6h-ZtM3q84ElZIbk76Io) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：MoticDSM
- **收录日期**：2024-08-20
- **PoC 状态**：Not yet public

## 描述

MoticDSM存在任意文件读取漏洞。此漏洞是由于style接口对于用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://s4e.io/tools/moticdsm-arbitrary-file-read
- https://ddpoc.com/DVB-2024-7938.html
- https://axsec.blog.csdn.net/article/details/141219553
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://www.6cloudtech.com/portal/article/index/id/1325.html
- http://16hangbo.com/jsrz/956.html
- https://zhuanlan.zhihu.com/p/4249525215
- https://t.me/s/djidks
- https://blog.csdn.net/qq_41904294/article/month/2024/08/02
