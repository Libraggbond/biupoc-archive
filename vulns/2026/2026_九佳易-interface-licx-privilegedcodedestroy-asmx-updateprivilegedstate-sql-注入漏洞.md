---
title: 九佳易 Interface/licx/PrivilegedCodeDestroy.asmx/UpdatePrivilegedState SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: ''
product: 九佳易Interface
published: '2026-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/L7_mvMKVL12hIDKg16yLaKMX_hlYnlbT_RI6xzr30JfVIG8feBCLnQAxw7-7o58UT4EDiH65JpHS7N4MIH3wCKdFT7sqZB8lIqsSxkxsh1-XAFB6iMK74FkYX4QkJKjzM_CM3MFjl-wWeEI
references:
- https://mrxn.net/jswz/a8erp-Interface-licx-PrivilegedCodeDestroy-sqli.html
- https://www.gm7.org/archives/46689
- https://zone.ci/secarticles/wx/501713.html
- https://www.ddpoc.com/DVB-2025-10468.html
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
---

# 九佳易 Interface/licx/PrivilegedCodeDestroy.asmx/UpdatePrivilegedState SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/L7_mvMKVL12hIDKg16yLaKMX_hlYnlbT_RI6xzr30JfVIG8feBCLnQAxw7-7o58UT4EDiH65JpHS7N4MIH3wCKdFT7sqZB8lIqsSxkxsh1-XAFB6iMK74FkYX4QkJKjzM_CM3MFjl-wWeEI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：九佳易Interface
- **收录日期**：2026-01-23
- **PoC 状态**：Not yet public

## 描述

九佳易管理系统是一款广泛应用于企业管理的信息系统。在该系统的 Interface/licx/PrivilegedCodeDestroy.asmx/UpdatePrivilegedState 接口中存在严重的SQL注入漏洞。攻击者可以通过构造恶意的code参数值，向服务器数据库注入恶意SQL代码，进而执行SQL命令。&nbsp;该漏洞，由于未对用户输入的code参数进行充分的过滤和验证，攻击者可以利用此漏洞直接操作数据库系统，甚至通过启用SQL Server的xp_cmdshell存储过程，实现远程命令执行（RCE），完全控制目标服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/a8erp-Interface-licx-PrivilegedCodeDestroy-sqli.html
- https://www.gm7.org/archives/46689
- https://zone.ci/secarticles/wx/501713.html
- https://www.ddpoc.com/DVB-2025-10468.html
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
