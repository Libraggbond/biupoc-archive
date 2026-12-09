---
title: MajorDoMo存在命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: MajorDoMo
published: '2026-05-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/G5Ur_oGLYU5werBAfHY74wz6o6-FRZV6crEfu4ZseTP6pMXhmWRGbJ6GKMOvCaajCznEx1q96nR0IvvB
references:
- https://nvd.nist.gov/vuln/detail/CVE-2023-50917
- https://www.cnblogs.com/LeouMaster/p/18200468
- https://github.com/0day404/HV-2024-POC/blob/main/MajorDoMo-thumb.php%E6%9C%AA%E6%8E%88%E6%9D%83RCE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0(CNVD-2024-02175).md
- https://stack.chaitin.com/vuldb/detail/5d1dedc3-3e73-4bc3-b7b1-22b84d696d2d
- https://cn-sec.com/archives/2675269.html
- https://pentest-tools.com/vulnerabilities-exploits/majordomo-thumbphp-os-command-injection_22450
- https://bitninja.com/blog/majordomo-command-injection-vulnerability-explained/
- https://chocapikk.com/posts/2026/majordomo-revisited/
- https://www.resecurity.com/blog/article/critical-majordomo-rce-cve-2026-27174-unauthenticated-remote-code-execution-analysis
- https://www.rapid7.com/db/modules/exploit/multi/http/majordomo_cmd_injection_rce/
---

# MajorDoMo存在命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G5Ur_oGLYU5werBAfHY74wz6o6-FRZV6crEfu4ZseTP6pMXhmWRGbJ6GKMOvCaajCznEx1q96nR0IvvB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：MajorDoMo
- **收录日期**：2026-05-06
- **PoC 状态**：Not yet public

## 描述

MajorDoMo存在命令执行漏洞,攻击者可以利用漏洞获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2023-50917
- https://www.cnblogs.com/LeouMaster/p/18200468
- https://github.com/0day404/HV-2024-POC/blob/main/MajorDoMo-thumb.php%E6%9C%AA%E6%8E%88%E6%9D%83RCE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0(CNVD-2024-02175).md
- https://stack.chaitin.com/vuldb/detail/5d1dedc3-3e73-4bc3-b7b1-22b84d696d2d
- https://cn-sec.com/archives/2675269.html
- https://pentest-tools.com/vulnerabilities-exploits/majordomo-thumbphp-os-command-injection_22450
- https://bitninja.com/blog/majordomo-command-injection-vulnerability-explained/
- https://chocapikk.com/posts/2026/majordomo-revisited/
- https://www.resecurity.com/blog/article/critical-majordomo-rce-cve-2026-27174-unauthenticated-remote-code-execution-analysis
- https://www.rapid7.com/db/modules/exploit/multi/http/majordomo_cmd_injection_rce/
