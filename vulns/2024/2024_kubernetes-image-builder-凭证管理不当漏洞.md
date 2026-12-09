---
title: Kubernetes Image Builder 凭证管理不当漏洞
cve: ''
severity: 严重
type: 其它
vendor: ''
product: Kubernetes Image Builder
published: '2024-10-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ub9PPXfdNNtDuGSOAVcr7s-H0Gnm7DHDcW766DvtC078STzYDhEYPvQOfMCRdosENF6meZ_B7gOBLo2ojCl3L4I5x-LXMeJVmm28eA
references:
- https://discuss.kubernetes.io/t/security-advisory-cve-2024-9486-and-cve-2024-9594-vm-images-built-with-kubernetes-image-builder-use-default-credentials/30119
- https://groups.google.com/g/kubernetes-security-announce/c/tuEsLUQu_PA
- https://github.com/kubernetes/kubernetes/issues/128006
- https://github.com/kubernetes/kubernetes/issues/128007
- https://nvd.nist.gov/vuln/detail/cve-2024-9486
- https://github.com/kubernetes-sigs/image-builder/pull/1595
- https://www.venustech.com.cn/new_type/aqtg/20241017/27969.html
- https://nic.seu.edu.cn/info/1047/1217.htm
- https://zeropath.com/blog/cve-2025-7342-kubernetes-image-builder-default-credentials-summary
- https://www.informationsecurity.com.tw/article/article_detail.aspx?aid=11326
- https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2024-133/
- https://kubernetes.io/docs/reference/issues-security/official-cve-feed/
- https://github.com/kubernetes/kubernetes/issues/133115
- https://www.bleepingcomputer.com/news/security/critical-kubernetes-image-builder-flaw-gives-ssh-root-access-to-vms/
- https://www.techradar.com/pro/security/critical-kubernetes-image-builder-credential-vulnerability-allows-for-virtual-machine-ssh-access
- https://www.theregister.com/security/2024/10/16/critical-kubernetes-image-builder-bug-allows-ssh-root-access/1184335
---

# Kubernetes Image Builder 凭证管理不当漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ub9PPXfdNNtDuGSOAVcr7s-H0Gnm7DHDcW766DvtC078STzYDhEYPvQOfMCRdosENF6meZ_B7gOBLo2ojCl3L4I5x-LXMeJVmm28eA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其它
- **影响产品**：Kubernetes Image Builder
- **收录日期**：2024-10-17
- **PoC 状态**：Not yet public

## 描述

Kubernetes Image Builder 凭证管理不当漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://discuss.kubernetes.io/t/security-advisory-cve-2024-9486-and-cve-2024-9594-vm-images-built-with-kubernetes-image-builder-use-default-credentials/30119
- https://groups.google.com/g/kubernetes-security-announce/c/tuEsLUQu_PA
- https://github.com/kubernetes/kubernetes/issues/128006
- https://github.com/kubernetes/kubernetes/issues/128007
- https://nvd.nist.gov/vuln/detail/cve-2024-9486
- https://github.com/kubernetes-sigs/image-builder/pull/1595
- https://www.venustech.com.cn/new_type/aqtg/20241017/27969.html
- https://nic.seu.edu.cn/info/1047/1217.htm
- https://zeropath.com/blog/cve-2025-7342-kubernetes-image-builder-default-credentials-summary
- https://www.informationsecurity.com.tw/article/article_detail.aspx?aid=11326
- https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2024-133/
- https://kubernetes.io/docs/reference/issues-security/official-cve-feed/
- https://github.com/kubernetes/kubernetes/issues/133115
- https://www.bleepingcomputer.com/news/security/critical-kubernetes-image-builder-flaw-gives-ssh-root-access-to-vms/
- https://www.techradar.com/pro/security/critical-kubernetes-image-builder-credential-vulnerability-allows-for-virtual-machine-ssh-access
- https://www.theregister.com/security/2024/10/16/critical-kubernetes-image-builder-bug-allows-ssh-root-access/1184335
