---
title: GitLab CE/EE 未授权 拒绝服务漏洞
cve: ''
severity: 高危
type: ''
vendor: gitlab
product: GitLab
published: '2024-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9ff1h8tmD962JF_PXTaw6R2f9ArE1zj0kQLFhG6PUj_sPh5eYelK-bhHXjXb9k4Ycglp8EbphTQqtR41LRou77f97ME
references:
- https://www.hkcert.org/tc/security-bulletin/gitlab-multiple-vulnerabilities_20260122
- https://nic.seu.edu.cn/info/1047/1210.htm
- https://www.nsfocus.net/vulndb/122629
- https://www.tenablecloud.cn/plugins/nessus/187605
- https://www.secrss.com/articles/35703
- https://lic.nuk.edu.tw/p/406-1012-86665,r73.php?Lang=zh-tw
- https://www.kjintelligent.com/hot_529448.html
- https://www.ithome.com.tw/news/173259
- https://hisecure.hinet.net/secureinfo/popup2.php?cert_id=HiNet-2026-0009
- https://www.anquanke.com/post/id/313477
- https://avd.aliyun.com/detail?id=AVD-2022-3482
- https://www.sentinelone.com/vulnerability-database/cve-2026-8280/
- https://ta0ing.github.io/article/659abcc5.html
- https://saucer-man.com/information-security/846.html
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-18-0-2-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-18-5-1-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-17-5-2-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-18-10-1-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-18-4-1-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-17-11-1-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-17-6-1-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-18-0-1-released/
- https://nvd.nist.gov/vuln/detail/CVE-2026-1102
- https://nvd.nist.gov/vuln/detail/CVE-2025-8099
- https://nvd.nist.gov/vuln/detail/CVE-2023-6386
- https://nvd.nist.gov/vuln/detail/cve-2023-2030
- https://nvd.nist.gov/vuln/detail/CVE-2025-4700
- https://nvd.nist.gov/vuln/detail/CVE-2025-0475
- https://nvd.nist.gov/vuln/detail/cve-2023-6489
- https://nvd.nist.gov/vuln/detail/CVE-2025-10004
- https://nvd.nist.gov/vuln/detail/CVE-2026-3988
- https://nvd.nist.gov/vuln/detail/CVE-2026-6713
- https://nvd.nist.gov/vuln/detail/cve-2021-39935
- https://nvd.nist.gov/vuln/detail/cve-2026-6515
- https://nvd.nist.gov/vuln/detail/cve-2026-1182
- https://nvd.nist.gov/vuln/detail/cve-2025-13927
- https://nvd.nist.gov/vuln/detail/cve-2026-3857
- https://nvd.nist.gov/vuln/detail/cve-2026-4363
- https://nvd.nist.gov/vuln/detail/cve-2026-1069
- https://nvd.nist.gov/vuln/detail/cve-2026-1751
- https://github.com/advisories/GHSA-v488-9cvj-5mx7
- https://app.opencve.io/cve/?page=10&vendor=gitlab
---

# GitLab CE/EE 未授权 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9ff1h8tmD962JF_PXTaw6R2f9ArE1zj0kQLFhG6PUj_sPh5eYelK-bhHXjXb9k4Ycglp8EbphTQqtR41LRou77f97ME) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：GitLab
- **收录日期**：2024-09-12
- **PoC 状态**：Not yet public

## 描述

No description available.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hkcert.org/tc/security-bulletin/gitlab-multiple-vulnerabilities_20260122
- https://nic.seu.edu.cn/info/1047/1210.htm
- https://www.nsfocus.net/vulndb/122629
- https://www.tenablecloud.cn/plugins/nessus/187605
- https://www.secrss.com/articles/35703
- https://lic.nuk.edu.tw/p/406-1012-86665,r73.php?Lang=zh-tw
- https://www.kjintelligent.com/hot_529448.html
- https://www.ithome.com.tw/news/173259
- https://hisecure.hinet.net/secureinfo/popup2.php?cert_id=HiNet-2026-0009
- https://www.anquanke.com/post/id/313477
- https://avd.aliyun.com/detail?id=AVD-2022-3482
- https://www.sentinelone.com/vulnerability-database/cve-2026-8280/
- https://ta0ing.github.io/article/659abcc5.html
- https://saucer-man.com/information-security/846.html
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-18-0-2-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-18-5-1-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-17-5-2-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-18-10-1-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-18-4-1-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-17-11-1-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-17-6-1-released/
- https://docs.gitlab.com/releases/patches/patch-release-gitlab-18-0-1-released/
- https://nvd.nist.gov/vuln/detail/CVE-2026-1102
- https://nvd.nist.gov/vuln/detail/CVE-2025-8099
- https://nvd.nist.gov/vuln/detail/CVE-2023-6386
- https://nvd.nist.gov/vuln/detail/cve-2023-2030
- https://nvd.nist.gov/vuln/detail/CVE-2025-4700
- https://nvd.nist.gov/vuln/detail/CVE-2025-0475
- https://nvd.nist.gov/vuln/detail/cve-2023-6489
- https://nvd.nist.gov/vuln/detail/CVE-2025-10004
- https://nvd.nist.gov/vuln/detail/CVE-2026-3988
- https://nvd.nist.gov/vuln/detail/CVE-2026-6713
- https://nvd.nist.gov/vuln/detail/cve-2021-39935
- https://nvd.nist.gov/vuln/detail/cve-2026-6515
- https://nvd.nist.gov/vuln/detail/cve-2026-1182
- https://nvd.nist.gov/vuln/detail/cve-2025-13927
- https://nvd.nist.gov/vuln/detail/cve-2026-3857
- https://nvd.nist.gov/vuln/detail/cve-2026-4363
- https://nvd.nist.gov/vuln/detail/cve-2026-1069
- https://nvd.nist.gov/vuln/detail/cve-2026-1751
- https://github.com/advisories/GHSA-v488-9cvj-5mx7
- https://app.opencve.io/cve/?page=10&vendor=gitlab
