---
title: EMC HomeBase Server SSL服务目录遍历任意文件上传漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: EMC HomeBase Server
published: '2010-02-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z_y2MqwiV-TWjAFsj5vD0kW13axx5juYGeUonl-P0SX6e97AMsNUu3yGEEj9B4ICNcvyNpt1pNZkr7tv_RpY0JSsTxYNXzAWR_qmK2fwO-ei3t-B0EK9geH5EzU
references:
- https://nvd.nist.gov/vuln/detail/CVE-2010-0620
- https://www.zerodayinitiative.com/advisories/ZDI-10-020/
- https://www.exploit-db.com/exploits/17219
- https://www.cve.org/CVERecord?id=CVE-2010-0620
- https://www.cvedetails.com/product/18867/EMC-Homebase-Server.html?vendor_id=964
- https://www.cvedetails.com/version/453543/EMC-Homebase-Server-6.2.html
---

# EMC HomeBase Server SSL服务目录遍历任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z_y2MqwiV-TWjAFsj5vD0kW13axx5juYGeUonl-P0SX6e97AMsNUu3yGEEj9B4ICNcvyNpt1pNZkr7tv_RpY0JSsTxYNXzAWR_qmK2fwO-ei3t-B0EK9geH5EzU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：EMC HomeBase Server
- **收录日期**：2010-02-25
- **PoC 状态**：Not yet public

## 描述

EMC HomeBase为异构环境提供了真正独立于硬件的服务器保护、迁移和恢复解决方案。 EMC HomeBase Server 6.2.3之前的6.2.x版本，6.3.2之前的6.3.x版本中的SSL服务没有正确地过滤参数中的“../”目录遍历符。远程攻击者可以指定任意文件名向服务器上传任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2010-0620
- https://www.zerodayinitiative.com/advisories/ZDI-10-020/
- https://www.exploit-db.com/exploits/17219
- https://www.cve.org/CVERecord?id=CVE-2010-0620
- https://www.cvedetails.com/product/18867/EMC-Homebase-Server.html?vendor_id=964
- https://www.cvedetails.com/version/453543/EMC-Homebase-Server-6.2.html
