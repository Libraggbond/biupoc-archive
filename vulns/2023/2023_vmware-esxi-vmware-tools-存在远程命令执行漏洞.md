---
title: VMware ESXi vmware-tools 存在远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: vmware
product: VMware ESXi vmware-tools
published: '2023-06-15 23:11:09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/E8Z11Jx2mkBNt7Oy0Rui-TikTCk63tRSM6ZaucC9Toh4jU59ak8qp2XrhJkmUzIwqOJFamMglpqrmeSkkcAJvTqC10pQGcQAHNt6WH9jlRQ
references:
- https://stack.chaitin.com/vuldb/detail/07905cac-444d-4c10-8700-42a86eebe273
- https://stack.chaitin.com/vuldb/detail/0b398c55-4740-4751-891a-7bc2b15b4263
- https://www.nics.nat.gov.tw/core_business/information_security_information_sharing/Vulnerability_Alerts/1531/
- https://www.secpod.com/blog/vulnerabilities-in-vmware-esxi-and-workstation-enable-execution-of-harmful-code-on-the-host/
- https://thehackernews.com/2025/07/fire-ant-exploits-vmware-flaw-to.html
- https://www.huntress.com/blog/esxi-vm-escape-exploit
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/25390
---

# VMware ESXi vmware-tools 存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E8Z11Jx2mkBNt7Oy0Rui-TikTCk63tRSM6ZaucC9Toh4jU59ak8qp2XrhJkmUzIwqOJFamMglpqrmeSkkcAJvTqC10pQGcQAHNt6WH9jlRQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：VMware ESXi vmware-tools
- **收录日期**：2023-06-15 23:11:09
- **PoC 状态**：Not yet public

## 描述

VMware Tools是美国威睿（VMware）公司的一款VMWare虚拟机自带的增强工具，它是VMware提供的用于增强虚拟显卡和硬盘性能、以及同步虚拟机与主机时钟的驱动程序。 VMware Tools存在安全漏洞，该漏洞源于无法验证主机到客户的操作，从而影响客户虚拟机的机密性和完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/07905cac-444d-4c10-8700-42a86eebe273
- https://stack.chaitin.com/vuldb/detail/0b398c55-4740-4751-891a-7bc2b15b4263
- https://www.nics.nat.gov.tw/core_business/information_security_information_sharing/Vulnerability_Alerts/1531/
- https://www.secpod.com/blog/vulnerabilities-in-vmware-esxi-and-workstation-enable-execution-of-harmful-code-on-the-host/
- https://thehackernews.com/2025/07/fire-ant-exploits-vmware-flaw-to.html
- https://www.huntress.com/blog/esxi-vm-escape-exploit
- https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/25390
