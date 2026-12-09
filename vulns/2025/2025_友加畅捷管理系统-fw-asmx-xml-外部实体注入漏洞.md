---
title: 友加畅捷管理系统 /fw.asmx XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 友加畅捷
product: 友加畅捷管理系统
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jmGjKd1D9nik3Fz3eFwOQU4LiZTrEKtcx6YD0ARwjOlN-It6F2utIbZFV8jaYgyUR3tanaJYpjjFUsR9LoA4D6Ueagbn2crEcGOQJNoAVO8swnP0LrujKwg
references:
- https://mrxn.net/jswz/youjiasoft-fw-xxe.html
- https://www.gm7.org/archives/18210
- https://cn-sec.com/archives/4788803.html
- https://security.zone.ci/secarticles/wx/476134.html
---

# 友加畅捷管理系统 /fw.asmx XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jmGjKd1D9nik3Fz3eFwOQU4LiZTrEKtcx6YD0ARwjOlN-It6F2utIbZFV8jaYgyUR3tanaJYpjjFUsR9LoA4D6Ueagbn2crEcGOQJNoAVO8swnP0LrujKwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：友加畅捷管理系统
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

友加畅捷管理系统存在一个XML外部实体注入（XXE）漏洞，攻击者可以通过构造恶意的XML请求读取服务器上的敏感文件或发起外部请求，可能导致敏感信息泄露或进一步的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/youjiasoft-fw-xxe.html
- https://www.gm7.org/archives/18210
- https://cn-sec.com/archives/4788803.html
- https://security.zone.ci/secarticles/wx/476134.html
