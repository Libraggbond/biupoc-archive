---
title: Zabbix Ping脚本 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: zabbix
product: Zabbix
published: '2024-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vmrG0tu9hkUEXPfz3FKENUCMGqI6ZXuXzqYoXkMKoGwfQRJFVC5Lnpj9-fjzkekY2_tBGgkPAeQEPJjlWaMc4bry472I
references:
- https://cloud.tencent.com/developer/article/2447923
- https://support.zabbix.com/browse/ZBX-25016
- https://cert.europa.eu/publications/security-advisories/2024-082/
- https://cybersecuritynews.com/zabbix-server-vulnerability/
- https://www.inetms.co.th/article-167451-the-vulnerability-in-the-zabbix-server-allows-an-attacker-to.html
- https://cyberpress.org/zabbix-monitoring-system-vulnerability/
- https://feedly.com/cve/vendors/zabbix
---

# Zabbix Ping脚本 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vmrG0tu9hkUEXPfz3FKENUCMGqI6ZXuXzqYoXkMKoGwfQRJFVC5Lnpj9-fjzkekY2_tBGgkPAeQEPJjlWaMc4bry472I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Zabbix
- **收录日期**：2024-08-14
- **PoC 状态**：Not yet public

## 描述

Zabbix是一个提供分布式系统监视以及网络监视功能的解决方案。由于Zabbix的Ping脚本未对输入的脚本参数进行转义或验证，登录管理员账号的攻击者可构造特定输入通过Ping脚本执行任意代码，进而控制服务器。受影响版本为6.4.0-6.4.15, 7.0.0alpha1-7.0.0rc2。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/2447923
- https://support.zabbix.com/browse/ZBX-25016
- https://cert.europa.eu/publications/security-advisories/2024-082/
- https://cybersecuritynews.com/zabbix-server-vulnerability/
- https://www.inetms.co.th/article-167451-the-vulnerability-in-the-zabbix-server-allows-an-attacker-to.html
- https://cyberpress.org/zabbix-monitoring-system-vulnerability/
- https://feedly.com/cve/vendors/zabbix
