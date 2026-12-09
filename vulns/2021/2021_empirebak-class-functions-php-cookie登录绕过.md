---
title: Empirebak /class/functions.php-cookie登录绕过
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: Empirebak
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B5zg6Oq-QCp4rFCfQiGUYgf5cjJ7lmCVZIn1WMiRaBQjwzWwKXH23Qc0ajBLTKSZgeCDzL-XRe6YnfEA9HF200All0OEmnRPvOc
references:
- https://www.ddpoc.com/DVB-2021-1873.html
---

# Empirebak /class/functions.php-cookie登录绕过

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B5zg6Oq-QCp4rFCfQiGUYgf5cjJ7lmCVZIn1WMiRaBQjwzWwKXH23Qc0ajBLTKSZgeCDzL-XRe6YnfEA9HF200All0OEmnRPvOc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Empirebak
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】帝国备份王（Empirebak） 【漏洞描述】该系统/class/functions.php文件存在登录绕过漏洞。由于登录认证cookie存在通用授权cookie导致攻击者直接可以利用通用cookie绕过登录。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1873.html
