---
title: 圣博润堡垒机 /fort/portal_login 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,HW-2025
vendor: ''
product: 圣博润堡垒机
published: '2025-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tVmma_vmJospx-ZwB50lgQdtOK6Tbc08v410UiW_8bm8ekxx_QnAET0DqiaH7BxbXNEExB5R17C-4QlGcBs_QsR9iutNMAqRQEZPJ20fgAh6MBc
references:
- https://avd.aliyun.com/detail?id=AVD-2024-1759775
- https://net.xju.edu.cn/info/1158/1680.htm
- https://vulners.com/cve/CVE-2025-12916
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-12916
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-43035
- http://download.csdn.net/blog/column/5967897/143561769
---

# 圣博润堡垒机 /fort/portal_login 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tVmma_vmJospx-ZwB50lgQdtOK6Tbc08v410UiW_8bm8ekxx_QnAET0DqiaH7BxbXNEExB5R17C-4QlGcBs_QsR9iutNMAqRQEZPJ20fgAh6MBc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,HW-2025
- **影响产品**：圣博润堡垒机
- **收录日期**：2025-07-04
- **PoC 状态**：Not yet public

## 描述

圣博润运维安全管理系统（堡垒机）是一款企业级运维安全管理产品，广泛部署于企业内网核心区域。该漏洞存在于堡垒机的登录接口 /fort/portal_login 中，攻击者可以通过构造恶意的请求数据，触发命令执行漏洞，可能导致权限接管或横向渗透，严重影响企业的运维安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-1759775
- https://net.xju.edu.cn/info/1158/1680.htm
- https://vulners.com/cve/CVE-2025-12916
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-12916
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-43035
- http://download.csdn.net/blog/column/5967897/143561769
