---
title: TerraMaster TOS < 4.2.07 未授权远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: terra-master
product: TerraMaster TOS
published: '2020-12-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/t4tvFHqdBRh2PVzUn66ksM4Z7ihAZ3Rv7N4tCCuZXDAcs_GisKjh1fYRgHQQwVdJC1L2ganSoqR3MM-73g0-vUKfu6WlG6C41ieTFE6yp44fMD1zow
references:
- https://security.zone.ci/aliyun/ali_nvd/105694.html
- https://github.com/tzwlhack/Vulnerability/blob/main/TerraMaster%20TOS%20%E6%9C%AA%E6%8E%88%E6%9D%83%20RCE%20(CVE-2020-28188).md
- https://qkl.seebug.org/vuldb/ssvid-99082
- https://www.ihteam.net/advisory/terramaster-tos-multiple-vulnerabilities/
- https://www.exploit-db.com/exploits/49330
- https://www.rapid7.com/db/vulnerabilities/terramaster-tos-cve-2020-28188/
- https://avd.aliyun.com/detail?id=AVD-2020-35665
- https://www.rapid7.com/db/modules/exploit/linux/http/terramaster_unauth_rce_cve_2022_24990/
- https://zhuanlan.zhihu.com/p/646400737
- https://www.cdcxht.com/4/9516/1518427
---

# TerraMaster TOS < 4.2.07 未授权远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t4tvFHqdBRh2PVzUn66ksM4Z7ihAZ3Rv7N4tCCuZXDAcs_GisKjh1fYRgHQQwVdJC1L2ganSoqR3MM-73g0-vUKfu6WlG6C41ieTFE6yp44fMD1zow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：TerraMaster TOS
- **收录日期**：2020-12-24
- **PoC 状态**：Not yet public

## 描述

An unauthenticated command-execution vulnerability exists in TerraMaster TOS through 4.2.06 via shell metacharacters in the Event parameter in include/makecvs.php during CSV creation.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.zone.ci/aliyun/ali_nvd/105694.html
- https://github.com/tzwlhack/Vulnerability/blob/main/TerraMaster%20TOS%20%E6%9C%AA%E6%8E%88%E6%9D%83%20RCE%20(CVE-2020-28188).md
- https://qkl.seebug.org/vuldb/ssvid-99082
- https://www.ihteam.net/advisory/terramaster-tos-multiple-vulnerabilities/
- https://www.exploit-db.com/exploits/49330
- https://www.rapid7.com/db/vulnerabilities/terramaster-tos-cve-2020-28188/
- https://avd.aliyun.com/detail?id=AVD-2020-35665
- https://www.rapid7.com/db/modules/exploit/linux/http/terramaster_unauth_rce_cve_2022_24990/
- https://zhuanlan.zhihu.com/p/646400737
- https://www.cdcxht.com/4/9516/1518427
