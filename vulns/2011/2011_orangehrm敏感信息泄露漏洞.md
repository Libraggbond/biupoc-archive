---
title: OrangeHRM敏感信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: OrangeHRM
published: '2011-09-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zB4IRM2KVdzBzwpl0imXZ0Sf5N87ka0NIBczzh7C_CIMDEgODzWIDbtdE0YW58hFFnHOtF7c7Um2vaq2
references: []
---

# OrangeHRM敏感信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zB4IRM2KVdzBzwpl0imXZ0Sf5N87ka0NIBczzh7C_CIMDEgODzWIDbtdE0YW58hFFnHOtF7c7Um2vaq2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：OrangeHRM
- **收录日期**：2011-09-24
- **PoC 状态**：Not yet public

## 描述

OrangeHRM是美国OrangeHRM公司的一套全面的人力资源管理系统（HRM）。该系统支持雇员资料管理、员工自服务、考勤等。 OrangeHRM 2.6.0.2版本中存在漏洞。由于在错误信息中揭露了安装路径，远程攻击者可借助直接请求.php文件获得敏感信息，该漏洞已在themes/orange/menu/Menu.php和某些其他文件中证实。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
