---
title: 索贝内容管理系统 /template/api/styleTypes 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2025
vendor: 索贝
product: 索贝内容管理系统
published: '2025-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZA-D-hZYtOvLuQur3-v1PkJwG8_fnLLknneYoDNy30AjDl0w7vr7jy4LFVjiL9VcQZGoTkz0S4KJcRH8Q7O8aWYPzOQ-aMmf4_bSI8YCnBY_6CaIRt_mbSntDr9_iYg
references:
- https://www.tutusec.com/2331.html
---

# 索贝内容管理系统 /template/api/styleTypes 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZA-D-hZYtOvLuQur3-v1PkJwG8_fnLLknneYoDNy30AjDl0w7vr7jy4LFVjiL9VcQZGoTkz0S4KJcRH8Q7O8aWYPzOQ-aMmf4_bSI8YCnBY_6CaIRt_mbSntDr9_iYg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2025
- **影响产品**：索贝内容管理系统
- **收录日期**：2025-07-25
- **PoC 状态**：Not yet public

## 描述

索贝内容管理系统是一款广泛应用于内容管理和发布的系统，提供高效的内容管理解决方案。系统的 /template/api/styleTypes 接口存在文件读取漏洞，未经身份验证的攻击者可利用该漏洞读取系统中的敏感文件，导致信息泄露和安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tutusec.com/2331.html
