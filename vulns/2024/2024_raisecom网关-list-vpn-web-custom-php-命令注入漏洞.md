---
title: RAISECOM网关 list_vpn_web_custom.php 命令注入漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: RAISECOM
published: '2024-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/q0ZHMnGATp0T0NCy3L6HrGRV5Xz1hYwOzxNv8EE1BLLBg3wBQM3GuWma5mHPCbWfLyvUwUid4q0R0rL1Ug9agHAytM8KuLoy7mZPTGKTed0wJavo
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-7469
- https://avd.aliyun.com/detail?id=AVD-2024-7469
- https://cve.imfht.com/detail/CVE-2024-7469
- https://www.cve.org/CVERecord?id=CVE-2024-7469
- https://cve.circl.lu/vuln/CVE-2024-7469
- https://github.com/h0e4a0r1t/h0e4a0r1t.github.io/blob/master/2024/sQrromK7x42JbLgY/Command%20Injection%20Vulnerability%20in%20RAISECOM%20Gateway%20Devices-list_vpn_web_custom.php.pdf
- https://vuldb.com/?id=273562
- http://16hangbo.com/jsrz/956.html
---

# RAISECOM网关 list_vpn_web_custom.php 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q0ZHMnGATp0T0NCy3L6HrGRV5Xz1hYwOzxNv8EE1BLLBg3wBQM3GuWma5mHPCbWfLyvUwUid4q0R0rL1Ug9agHAytM8KuLoy7mZPTGKTed0wJavo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：RAISECOM
- **收录日期**：2024-08-07
- **PoC 状态**：Not yet public

## 描述

Raisecom MSG1200等都是中国瑞斯达康（Raisecom）公司的一款千兆融合网关。 Raisecom MSG1200、Raisecom MSG2100E、Raisecom MSG2200和Raisecom MSG2300 3.90版本存在操作系统命令注入漏洞，该漏洞源于文件/vpn/list_vpn_web_custom.php的参数template/stylenum会导致操作系统命令注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-7469
- https://avd.aliyun.com/detail?id=AVD-2024-7469
- https://cve.imfht.com/detail/CVE-2024-7469
- https://www.cve.org/CVERecord?id=CVE-2024-7469
- https://cve.circl.lu/vuln/CVE-2024-7469
- https://github.com/h0e4a0r1t/h0e4a0r1t.github.io/blob/master/2024/sQrromK7x42JbLgY/Command%20Injection%20Vulnerability%20in%20RAISECOM%20Gateway%20Devices-list_vpn_web_custom.php.pdf
- https://vuldb.com/?id=273562
- http://16hangbo.com/jsrz/956.html
