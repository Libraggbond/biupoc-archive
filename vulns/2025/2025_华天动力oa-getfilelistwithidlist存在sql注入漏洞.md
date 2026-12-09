---
title: 华天动力OA getFileListWithIdList存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 华天动力
product: 华天动力OA
published: '2025-12-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/freo6zD1mIoNzKoXj6XxWKJpUvZf7VAbVOHtUE0VhVf7746csP9F9KLmZ3rE9vteTyC3m5iV-0c7HiPy1iJmhicXRZaPTLlbhtsR6FvK6bTw
references:
- https://ddpoc.com/DVB-2025-10411.html
- https://www.ddpoc.com/DVB-2021-2724.html
- https://www.ddpoc.com/DVB-2023-5047.html
- https://ddpoc.com/DVB-2024-8104.html
- https://47.114.112.33/DVB-2024-5866.html
---

# 华天动力OA getFileListWithIdList存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/freo6zD1mIoNzKoXj6XxWKJpUvZf7VAbVOHtUE0VhVf7746csP9F9KLmZ3rE9vteTyC3m5iV-0c7HiPy1iJmhicXRZaPTLlbhtsR6FvK6bTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：华天动力OA
- **收录日期**：2025-12-04
- **PoC 状态**：Not yet public

## 描述

华天动力OA系统中的 `getFileListWithIdList`接口存在SQL注入漏洞，该漏洞允许攻击者通过构造恶意输入，直接操控后端数据库查询。这种缺乏输入验证和参数化处理的情况，可能导致攻击者执行任意SQL命令，从而获取、修改或删除敏感数据。该漏洞的存在不仅威胁到系统数据的完整性与保密性，也可能导致更严重的安全事件。因此，建议尽快对该接口进行安全加固，引入有效的输入过滤和参数化查询，以防范SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10411.html
- https://www.ddpoc.com/DVB-2021-2724.html
- https://www.ddpoc.com/DVB-2023-5047.html
- https://ddpoc.com/DVB-2024-8104.html
- https://47.114.112.33/DVB-2024-5866.html
