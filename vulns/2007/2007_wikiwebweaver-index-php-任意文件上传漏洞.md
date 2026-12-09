---
title: WikiWebWeaver'index.php' 任意文件上传漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: WikiWebWeaver
published: '2007-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KEyQAS7hjEVOr2Kh91M07WmXKvyiAAuUdaXHMSW7Bheu6ZHcUVpZ1wRfWS19YoOiiOYgDi0gvJcJ0Gy_9RNJxGx3dOf-asZo4cPy5Q
references:
- https://nvd.nist.gov/vuln/detail/CVE-2007-4182
- https://exchange.xforce.ibmcloud.com/vulnerabilities/35736
- https://cve.imfht.com/detail/CVE-2007-4182?lang=en
- https://zone.ci/aliyun/ali_nvd/224828.html
- https://www.threatquarters.com/cves/CVE-2007-4182
---

# WikiWebWeaver'index.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KEyQAS7hjEVOr2Kh91M07WmXKvyiAAuUdaXHMSW7Bheu6ZHcUVpZ1wRfWS19YoOiiOYgDi0gvJcJ0Gy_9RNJxGx3dOf-asZo4cPy5Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：WikiWebWeaver
- **收录日期**：2007-08-08
- **PoC 状态**：Not yet public

## 描述

WikiWebWeaver 1.1版本及其早期版本的index.php中存在不限制文件上传漏洞。远程攻击者可以借助指名一个具有双重扩展名的文件名的上传操作，例如在data/documents/中获得的.gif.php，上传并执行任意PHP指令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2007-4182
- https://exchange.xforce.ibmcloud.com/vulnerabilities/35736
- https://cve.imfht.com/detail/CVE-2007-4182?lang=en
- https://zone.ci/aliyun/ali_nvd/224828.html
- https://www.threatquarters.com/cves/CVE-2007-4182
