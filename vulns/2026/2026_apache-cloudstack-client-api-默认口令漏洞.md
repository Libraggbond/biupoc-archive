---
title: Apache CloudStack /client/api/ 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: apache
product: Apache CloudStack
published: '2026-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0IOznAbnXpVDuC5SPqzHfKl6ZbvWXe9ugA9rNEVwKlJqzSIfuIcI8ZmqYdFRlGiF4uSCPDMYKHAYKQ32qHgvURhG9PETZEu9NseK_w
references:
- https://cloudstack.apache.org/blog/cve-advisories-4.19.3.0-4.20.1.0/
- https://github.com/advisories/GHSA-wrfv-q4v6-cw3x
- https://nvd.nist.gov/vuln/detail/CVE-2024-39864
- https://nic.seu.edu.cn/info/1047/1159.htm
- https://rivers.chaitin.cn/blog/cq94v1h0lnechd244cd0
- https://cve.imfht.com/detail/CVE-2024-42062
- https://www.venustech.com.cn/new_type/aqtg/20240708/27727.html
- https://www.shapeblue.com/shapeblue-security-advisory-apache-cloudstack-security-releases-4-19-3-0-and-4-20-1-0/
- https://nvd.nist.gov/vuln/detail/CVE-2025-26521
- https://cloudstack.apache.org/blog/cve-advisories-4.20.2.0-4.22.0.0/
---

# Apache CloudStack /client/api/ 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0IOznAbnXpVDuC5SPqzHfKl6ZbvWXe9ugA9rNEVwKlJqzSIfuIcI8ZmqYdFRlGiF4uSCPDMYKHAYKQ32qHgvURhG9PETZEu9NseK_w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Apache CloudStack
- **收录日期**：2026-04-30
- **PoC 状态**：Not yet public

## 描述

Apache CloudStack 是 Apache 软件基金会开源的基础设施即服务（IaaS）云计算管理平台，能够统一管理大规模计算、存储和网络资源。该产品支持多租户隔离、弹性伸缩、快照备份和资源配额管理，提供完整的虚拟机生命周期管理能力，广泛应用于企业私有云、混合云和公有云服务商的基础设施管理场景。Apache CloudStack /client/api/ 接口存在默认口令漏洞，攻击者可利用默认凭据获取管理员权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloudstack.apache.org/blog/cve-advisories-4.19.3.0-4.20.1.0/
- https://github.com/advisories/GHSA-wrfv-q4v6-cw3x
- https://nvd.nist.gov/vuln/detail/CVE-2024-39864
- https://nic.seu.edu.cn/info/1047/1159.htm
- https://rivers.chaitin.cn/blog/cq94v1h0lnechd244cd0
- https://cve.imfht.com/detail/CVE-2024-42062
- https://www.venustech.com.cn/new_type/aqtg/20240708/27727.html
- https://www.shapeblue.com/shapeblue-security-advisory-apache-cloudstack-security-releases-4-19-3-0-and-4-20-1-0/
- https://nvd.nist.gov/vuln/detail/CVE-2025-26521
- https://cloudstack.apache.org/blog/cve-advisories-4.20.2.0-4.22.0.0/
