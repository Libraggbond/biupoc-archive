---
title: Linux Kernel ksmbd SMB2_TREE_DISCONNECT 资源管理错误漏洞
cve: ''
severity: 高危
type: Dos
vendor: ''
product: Linux Kernel
published: '2024-03-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f0CC2oW7yPTmFyaDBEokvG1jSVfjLzm9tiehZ53RXi6WCYX0k4r1Et-JtyANBv4cIvzAqYKFsAW1zYfurDyZtFl4RdGYs1L5AaaFq8TegeLA0Rx5x-x6SmIziQ
references:
- https://xxb.ecust.edu.cn/2023/0522/c10001726a10017737/page.htm
- https://www.wiz.io/blog/cve-2022-47939-critical-vulnerability-linux-kernel-ksmbd-module-everything-you-ne
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.SMB:KSMBD-SMB2-TREE-DISCNT-UAF.html
- https://kudelskisecurity.com/research/linux-kernel-ksmbd-remote-code-execution-vulnerability
- https://nic.seu.edu.cn/info/1047/1315.htm
- https://cyberhoot.com/zh-CN/%E6%96%B0%E9%97%BB/%E6%96%B0%E7%9A%84-Linux-%E5%86%85%E6%A0%B8-bug-%E6%98%AF%E7%8E%B0%E5%9C%A8%E7%9A%84-%E6%9D%A5%E8%AF%91%E5%80%BC%E9%9C%80%E7%AB%8B%E5%88%86%E5%8F%91%EF%BC%8C%E5%8C%85%E5%90%ABksmbd-%E6%96%B9%E6%A1%88/
- https://www.klepb.klcg.gov.tw/tw/klepb1/3522-265554.html
- https://www.deepseas.com/resources/threat-intel/linux-kernel-ksmbd-use-after-free-vulnerability/
- https://www.sentinelone.com/vulnerability-database/cve-2023-32254/
- https://explore.alas.aws.amazon.com/CVE-2023-32254.html
- https://nvd.nist.gov/vuln/detail/CVE-2022-47939
---

# Linux Kernel ksmbd SMB2_TREE_DISCONNECT 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f0CC2oW7yPTmFyaDBEokvG1jSVfjLzm9tiehZ53RXi6WCYX0k4r1Et-JtyANBv4cIvzAqYKFsAW1zYfurDyZtFl4RdGYs1L5AaaFq8TegeLA0Rx5x-x6SmIziQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dos
- **影响产品**：Linux Kernel
- **收录日期**：2024-03-29
- **PoC 状态**：Not yet public

## 描述

Linux内核的ksmbd中存在特定指针释放后重复使用的漏洞。该漏洞是由于在处理SMB2_TREE_DISCONNECT请求时未能验证对象是否存在造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://xxb.ecust.edu.cn/2023/0522/c10001726a10017737/page.htm
- https://www.wiz.io/blog/cve-2022-47939-critical-vulnerability-linux-kernel-ksmbd-module-everything-you-ne
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.SMB:KSMBD-SMB2-TREE-DISCNT-UAF.html
- https://kudelskisecurity.com/research/linux-kernel-ksmbd-remote-code-execution-vulnerability
- https://nic.seu.edu.cn/info/1047/1315.htm
- https://cyberhoot.com/zh-CN/%E6%96%B0%E9%97%BB/%E6%96%B0%E7%9A%84-Linux-%E5%86%85%E6%A0%B8-bug-%E6%98%AF%E7%8E%B0%E5%9C%A8%E7%9A%84-%E6%9D%A5%E8%AF%91%E5%80%BC%E9%9C%80%E7%AB%8B%E5%88%86%E5%8F%91%EF%BC%8C%E5%8C%85%E5%90%ABksmbd-%E6%96%B9%E6%A1%88/
- https://www.klepb.klcg.gov.tw/tw/klepb1/3522-265554.html
- https://www.deepseas.com/resources/threat-intel/linux-kernel-ksmbd-use-after-free-vulnerability/
- https://www.sentinelone.com/vulnerability-database/cve-2023-32254/
- https://explore.alas.aws.amazon.com/CVE-2023-32254.html
- https://nvd.nist.gov/vuln/detail/CVE-2022-47939
