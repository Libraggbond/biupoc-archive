---
title: HP 3COM/H3C Intelligent Management Center tftpserver opcode_table远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: H3C Intelligent Management Center
published: '2011-05-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c2BIvfke9MVfCjN7vrIFqD3BT9-96x56CCjFKs0X7hUqBdWSlxW-RwcnMnzPW3g2IYSK6JAgVhjIRWX5O_3VmROuw7O5YJPtbBBa5ORFTnUTOUQRpx9kP7K8F-LSFneFRrq7Chl8EVTkFbtYX5k
references:
- https://www.nsfocus.net/vulndb/16824
- https://seclists.org/bugtraq/2011/May/87
- https://www.zerodayinitiative.com/advisories/ZDI-11-165/
- https://www.nsfocus.net/vulndb/16822
- https://cve.imfht.com/detail/CVE-2011-1853?lang=en
- https://fortiguard.fortinet.com/encyclopedia/ips/27694
- https://nvd.nist.gov/vuln/detail/CVE-2011-1853
- https://github.com/advisories/GHSA-mcg8-rv6g-6g29
---

# HP 3COM/H3C Intelligent Management Center tftpserver opcode_table远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c2BIvfke9MVfCjN7vrIFqD3BT9-96x56CCjFKs0X7hUqBdWSlxW-RwcnMnzPW3g2IYSK6JAgVhjIRWX5O_3VmROuw7O5YJPtbBBa5ORFTnUTOUQRpx9kP7K8F-LSFneFRrq7Chl8EVTkFbtYX5k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：H3C Intelligent Management Center
- **收录日期**：2011-05-14
- **PoC 状态**：Not yet public

## 描述

H3C智能管理中心(H3C Intelligent Management Center，以下简称H3C iMC)是一款惠普公司发行的下一代业务智能管理平台。 HP 3COM/H3C Intelligent Management Center中存在任意代码执行漏洞。此漏洞位于UDP端口69上默认监听的tftpserver.exe组件。当处理包的操作码命令时，程序使用该值检查函数指针表，然后调用已计算的地址。远程攻击者可以通过提供一个超大的或无效的值，在SYSTEM用户级别下执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/16824
- https://seclists.org/bugtraq/2011/May/87
- https://www.zerodayinitiative.com/advisories/ZDI-11-165/
- https://www.nsfocus.net/vulndb/16822
- https://cve.imfht.com/detail/CVE-2011-1853?lang=en
- https://fortiguard.fortinet.com/encyclopedia/ips/27694
- https://nvd.nist.gov/vuln/detail/CVE-2011-1853
- https://github.com/advisories/GHSA-mcg8-rv6g-6g29
