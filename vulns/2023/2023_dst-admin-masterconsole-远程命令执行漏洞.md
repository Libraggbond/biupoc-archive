---
title: dst-admin masterConsole 远程命令执行漏洞
cve: ''
severity: 高危
type: 命令注入
vendor: ''
product: dst-admin
published: '2023-06-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IciaWTPhg-AVMrSXhPty0zIGbt1BKORpsyc_IsZfaHbvTkkHGMymIhEo9PclROgpB9_Ix8tajirLG5h1EU9mZgdCWb2xJwNVCDlH
references:
- https://www.ddpoc.com/DVB-2023-4592.html
---

# dst-admin masterConsole 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IciaWTPhg-AVMrSXhPty0zIGbt1BKORpsyc_IsZfaHbvTkkHGMymIhEo9PclROgpB9_Ix8tajirLG5h1EU9mZgdCWb2xJwNVCDlH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令注入
- **影响产品**：dst-admin
- **收录日期**：2023-06-29
- **PoC 状态**：Not yet public

## 描述

dst-admin饥荒管理后台是qinming99个人开发者的一个用 Java 语言编写的 web 程序。dst-admin1.5.0版本存在命令注入漏洞，通过参数messager可以进行系统命令注入，攻击者可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4592.html
