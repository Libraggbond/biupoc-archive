---
title: 网神SecGate 3600 防火墙sys_export_conf_local_save接口存在任意文件包含漏洞
cve: ''
severity: 高危
type: 文件包含
vendor: ''
product: 网神SecGate
published: '2023-10-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EotLqauOANi5WPkg1fjGvWHO6hM3ntttIr6jfPm2ojtqYNQU7JyxylZNzfBIJ36XKcLfdrO5v5BFhwJpSC22G3rebaEFuhHK2JkSo1ZQuigEy_26KxQB2rEzAOqy71XaVwgtST3-zqz9P0U9ro2k7yG23jFK
references:
- https://blog.csdn.net/2401_84300128/article/details/138430223
- https://stack.chaitin.com/poc/detail/3431
- https://www.ddpoc.com/DVB-2023-4644.html
- https://cn-sec.com/archives/2532624.html
- https://github.com/gobysec/GobyVuls/blob/master/Netgod_SecGate_3600_Firewall%20sys_export_conf_local_save_File_Read_Vulnerability.md
- https://tencentcloud.csdn.net/69ea320254b52172bc6d6b9d.html
---

# 网神SecGate 3600 防火墙sys_export_conf_local_save接口存在任意文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EotLqauOANi5WPkg1fjGvWHO6hM3ntttIr6jfPm2ojtqYNQU7JyxylZNzfBIJ36XKcLfdrO5v5BFhwJpSC22G3rebaEFuhHK2JkSo1ZQuigEy_26KxQB2rEzAOqy71XaVwgtST3-zqz9P0U9ro2k7yG23jFK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件包含
- **影响产品**：网神SecGate
- **收录日期**：2023-10-07
- **PoC 状态**：Not yet public

## 描述

网神SecGate 3600 防火墙sys_export_conf_local_save接口存在任意文件包含漏洞，可导致系统敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/2401_84300128/article/details/138430223
- https://stack.chaitin.com/poc/detail/3431
- https://www.ddpoc.com/DVB-2023-4644.html
- https://cn-sec.com/archives/2532624.html
- https://github.com/gobysec/GobyVuls/blob/master/Netgod_SecGate_3600_Firewall%20sys_export_conf_local_save_File_Read_Vulnerability.md
- https://tencentcloud.csdn.net/69ea320254b52172bc6d6b9d.html
