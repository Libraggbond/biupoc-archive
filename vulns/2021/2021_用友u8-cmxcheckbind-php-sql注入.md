---
title: 用友U8 CmxcheckBind.php sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8+
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0w8TNixAnD_5xjjuhUTMXoUXRrxw3BoI5lEkfZOKngUTc6jMPZ389hEkmwuVF4uA5hffxYg2nk2P3zRi
references:
- https://www.ddpoc.com/DVB-2021-2199.html
---

# 用友U8 CmxcheckBind.php sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0w8TNixAnD_5xjjuhUTMXoUXRrxw3BoI5lEkfZOKngUTc6jMPZ389hEkmwuVF4uA5hffxYg2nk2P3zRi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】用友优普U8 【涉及版本】用友优普U8【漏洞描述】用友U8平台CmxcheckBind.php文件的a参数存在sql注入，进一步获得数据库信息，导致无限制写shell，进而获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2199.html
