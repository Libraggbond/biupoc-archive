---
title: Langflow auto_login 存在 access token 泄露漏洞
cve: ''
severity: 高危
type: 信息泄漏
vendor: langflow
product: Langflow
published: '2026-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UuKQV0KcZy6WepcboA09MNrppHP2OO5VkOWUuGcRtOBHtATSXewdIFfTwRUbeUb10JPf-sEjccwS-G7afMUxXXBKQ-8v1E2j8ZboKOhDyQ
references:
- https://www.ddpoc.com/DVB-2026-10989.html
- https://avd.aliyun.com/detail?id=AVD-2026-1867169
- https://www.tenable.com/plugins/nessus/304684
- https://www.gm7.org/archives/57093
- https://github.com/langflow-ai/langflow/security/advisories/GHSA-vwmf-pq79-vjvx
- https://www.coresecurity.com/core-labs/exploits
---

# Langflow auto_login 存在 access token 泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UuKQV0KcZy6WepcboA09MNrppHP2OO5VkOWUuGcRtOBHtATSXewdIFfTwRUbeUb10JPf-sEjccwS-G7afMUxXXBKQ-8v1E2j8ZboKOhDyQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：Langflow
- **收录日期**：2026-03-20
- **PoC 状态**：Not yet public

## 描述

Langflow auto_login 存在 access token 泄露漏洞，是由于当 AUTO_LOGIN=true （默认值）时，获取超级用户令牌。无需授权即可登录后台获取管理员权限，进而控制整个系统，属于高危未授权访问漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-10989.html
- https://avd.aliyun.com/detail?id=AVD-2026-1867169
- https://www.tenable.com/plugins/nessus/304684
- https://www.gm7.org/archives/57093
- https://github.com/langflow-ai/langflow/security/advisories/GHSA-vwmf-pq79-vjvx
- https://www.coresecurity.com/core-labs/exploits
