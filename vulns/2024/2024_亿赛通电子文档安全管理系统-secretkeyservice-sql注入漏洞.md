---
title: 亿赛通电子文档安全管理系统 SecretKeyService SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2024-05-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8OdPWjwVpfsjYRil8rvkJTmGMOzMr-jbX6CKnjRnJKrio1Kp3CqHZQnlHsw1KMdnzwcG9Bd7_vZOaimbd83DCW46HjCajQUtkM1OBSFaj6eB9iFKY6NCTMrsmMXYzACKY6jO
references:
- https://www.ddpoc.com/DVB-2024-7107.html
---

# 亿赛通电子文档安全管理系统 SecretKeyService SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8OdPWjwVpfsjYRil8rvkJTmGMOzMr-jbX6CKnjRnJKrio1Kp3CqHZQnlHsw1KMdnzwcG9Bd7_vZOaimbd83DCW46HjCajQUtkM1OBSFaj6eB9iFKY6NCTMrsmMXYzACKY6jO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-05-16
- **PoC 状态**：Not yet public

## 描述

由于亿赛通电子文档安全管理系统 SecretKeyService接口的id参数处对传入的数据没有预编译和充足的校验，导致该接口存在SQL注入漏洞，未授权的攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7107.html
