---
title: Apache NiFi API 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: apache
product: Apache NiFi
published: '2024-12-10 15:46:18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b4OKSJAL1IhscQvbhR_Mxe3plo-b_j2Z-sVh2YejWClqg_TQMzPzZs8y971Ct8m3I_6g9Vxskzdvlm80uoHaqujFiQ
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-NiFi-Api-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-RCE.md
- https://www.modb.pro/db/157071
- https://www.secevery.com/toBugInfo?id=1866391129291538433
- https://blog.csdn.net/murphysec/article/details/132101258
- https://avd.aliyun.com/detail?id=AVD-2023-36542
- https://www.ddpoc.com/DVB-2021-2237.html
- https://github.com/imjdl/Apache-NiFi-Api-RCE
- https://nvd.nist.gov/vuln/detail/CVE-2023-34468
- https://www.rapid7.com/db/modules/exploit/linux/http/apache_nifi_h2_rce/
- https://nifi.apache.org/security.html#CVE-2023-34468
---

# Apache NiFi API 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b4OKSJAL1IhscQvbhR_Mxe3plo-b_j2Z-sVh2YejWClqg_TQMzPzZs8y971Ct8m3I_6g9Vxskzdvlm80uoHaqujFiQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Apache NiFi
- **收录日期**：2024-12-10 15:46:18
- **PoC 状态**：Not yet public

## 描述

Apache NiFi 是美国阿帕奇（Apache）基金会的一套数据处理和分发系统。该系统主要用于数据路由、转换和系统中介逻辑。Apache NiFi 存在远程命令执行漏洞， 攻击者可以利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-NiFi-Api-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-RCE.md
- https://www.modb.pro/db/157071
- https://www.secevery.com/toBugInfo?id=1866391129291538433
- https://blog.csdn.net/murphysec/article/details/132101258
- https://avd.aliyun.com/detail?id=AVD-2023-36542
- https://www.ddpoc.com/DVB-2021-2237.html
- https://github.com/imjdl/Apache-NiFi-Api-RCE
- https://nvd.nist.gov/vuln/detail/CVE-2023-34468
- https://www.rapid7.com/db/modules/exploit/linux/http/apache_nifi_h2_rce/
- https://nifi.apache.org/security.html#CVE-2023-34468
