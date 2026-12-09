---
title: Western Digital WD My Book World 无效身份验证漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: ''
product: Western Digital WD My Book World
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/M96PMX0QSq82hDbHDQzKxSmsG0stG3GyaFSUtVrtRpc-77zSdFDnGFY7aVDbqUH4eqSgtSxKxpkoqc_vg2ZKpGUT8YRBdZjSXwZXd6z-V8eXloS_
references:
- https://www.ddpoc.com/DVB-2021-1977.html
---

# Western Digital WD My Book World 无效身份验证漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M96PMX0QSq82hDbHDQzKxSmsG0stG3GyaFSUtVrtRpc-77zSdFDnGFY7aVDbqUH4eqSgtSxKxpkoqc_vg2ZKpGUT8YRBdZjSXwZXd6z-V8eXloS_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Western Digital WD My Book World
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Western Digital WD My Book World 【涉及版本】Western Digital WD My Book World II1.02.12及之前版本 【漏洞描述】该设备存在失效身份验证安全漏洞。恶意攻击者无需进行身份验证即可访问/admin/目录，从/admin/system_advanced.php?lang=en中开启SSH，并用默认root密码welc0me登录。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1977.html
