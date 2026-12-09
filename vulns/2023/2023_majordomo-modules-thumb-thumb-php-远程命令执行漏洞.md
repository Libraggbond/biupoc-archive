---
title: MajorDoMo /modules/thumb/thumb.php 远程命令执行漏洞
cve: ''
severity: 严重
type: 其他
vendor: ''
product: MajorDoMo
published: '2023-12-17 23:13:43'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cClr7D_SBRGVmzKEkH209Z2ZQvePC9Msq6gaL_5NowMMEm9pV3yuA7svfRMcYPllCYuQ2ucDMk503i6eTlsbfXhO8HGAjqVDXioSbRJ3SWiN
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MajorDoMo/MajorDoMo-thumb.php%E6%9C%AA%E6%8E%88%E6%9D%83RCE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0(CNVD-2024-02175).md
- https://stack.chaitin.com/vuldb/detail/5d1dedc3-3e73-4bc3-b7b1-22b84d696d2d
- https://www.cnblogs.com/LeouMaster/p/18200468
- https://blog.csdn.net/qq_41904294/article/details/137808307
- https://cn-sec.com/archives/3846573.html
- https://github.com/Chocapikk/CVE-2023-50917
- https://nvd.nist.gov/vuln/detail/CVE-2023-50917
- https://pentest-tools.com/vulnerabilities-exploits/majordomo-thumbphp-os-command-injection_22450
- https://www.sentinelone.com/vulnerability-database/cve-2023-50917/
- https://systemweakness.com/cve-2023-50917-majordomo-mayhem-exploiting-vulnerabilities-with-shodan-28130dd8eff7
---

# MajorDoMo /modules/thumb/thumb.php 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cClr7D_SBRGVmzKEkH209Z2ZQvePC9Msq6gaL_5NowMMEm9pV3yuA7svfRMcYPllCYuQ2ucDMk503i6eTlsbfXhO8HGAjqVDXioSbRJ3SWiN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：MajorDoMo
- **收录日期**：2023-12-17 23:13:43
- **PoC 状态**：Not yet public

## 描述

MajorDoMo是MajorDoMo社区的一个开源DIY智能家居自动化平台。 MajorDoMo 0662e5e之前版本存在安全漏洞，该漏洞源于文件thumb.php存在命令执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MajorDoMo/MajorDoMo-thumb.php%E6%9C%AA%E6%8E%88%E6%9D%83RCE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0(CNVD-2024-02175).md
- https://stack.chaitin.com/vuldb/detail/5d1dedc3-3e73-4bc3-b7b1-22b84d696d2d
- https://www.cnblogs.com/LeouMaster/p/18200468
- https://blog.csdn.net/qq_41904294/article/details/137808307
- https://cn-sec.com/archives/3846573.html
- https://github.com/Chocapikk/CVE-2023-50917
- https://nvd.nist.gov/vuln/detail/CVE-2023-50917
- https://pentest-tools.com/vulnerabilities-exploits/majordomo-thumbphp-os-command-injection_22450
- https://www.sentinelone.com/vulnerability-database/cve-2023-50917/
- https://systemweakness.com/cve-2023-50917-majordomo-mayhem-exploiting-vulnerabilities-with-shodan-28130dd8eff7
