---
title: Newtec Satellite Modem存在命令注入漏洞
cve: ''
severity: 严重
type: 命令注入
vendor: ''
product: Newtec Satellite Modem
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GxRhcaRu4DmjfWCR_19t0gXXt2FeitC1u8BXjU9Cl9FJRBHjSCkuKIy9kbW7frTH44McqwVFPObF8YFmgd8oVAH42tOI_uW2wA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-13502
- https://www.ddpoc.com/DVB-2025-9038.html
- https://avd.aliyun.com/detail?id=AVD-2024-13502
- https://vuldb.com/vuln/292445
- https://www.secrss.com/articles/77789
- https://nvd.nist.gov/vuln/detail/CVE-2024-13503
- https://vuldb.com/vuln/292446
- https://www.usenix.org/system/files/usenixsecurity24_slides-bisping.pdf
- https://dl.acm.org/doi/10.5555/3698900.3699240
- https://jwillbold.com/paper/willbold2024vsaster.pdf
---

# Newtec Satellite Modem存在命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GxRhcaRu4DmjfWCR_19t0gXXt2FeitC1u8BXjU9Cl9FJRBHjSCkuKIy9kbW7frTH44McqwVFPObF8YFmgd8oVAH42tOI_uW2wA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令注入
- **影响产品**：Newtec Satellite Modem
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

Newtec Satellite Modem 是比利时 Newtec 公司生产的一系列 卫星调制解调器（SatelliteModem）。这些设备主要用于通过卫星进行高速数据通信，广泛应用于广播、政府、军事、企业、海事和航空等领域。调制解调器的 Web 管理界面中用于配置多播的`commit_multicast` 页面在将请求中的传入数据传递给 bash 脚本中的 `eval` 语句之前，会对其解析不当。这允许攻击者注入任意shell 命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-13502
- https://www.ddpoc.com/DVB-2025-9038.html
- https://avd.aliyun.com/detail?id=AVD-2024-13502
- https://vuldb.com/vuln/292445
- https://www.secrss.com/articles/77789
- https://nvd.nist.gov/vuln/detail/CVE-2024-13503
- https://vuldb.com/vuln/292446
- https://www.usenix.org/system/files/usenixsecurity24_slides-bisping.pdf
- https://dl.acm.org/doi/10.5555/3698900.3699240
- https://jwillbold.com/paper/willbold2024vsaster.pdf
