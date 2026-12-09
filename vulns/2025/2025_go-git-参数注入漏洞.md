---
title: go-git 参数注入漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: go-git
published: '2025-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LzDqApJnI7HXAu1aJp28ZpQy1MsMU_Mse0LUNd_JllKqhFRUGglMpYfkrm4DGPnqPcs
references:
- https://github.com/go-git/go-git/security/advisories/GHSA-v725-9546-7q7m
- https://nvd.nist.gov/vuln/detail/CVE-2025-21613
- https://avd.aliyun.com/detail?id=AVD-2025-21613
- https://www.venustech.com.cn/new_type/aqtg/20250108/28271.html
- https://nic.seu.edu.cn/info/1047/1192.htm
- https://www.knowsafe.com/ti/info/0/992466
- https://www.anquanke.com/post/id/303354
- https://cn-sec.com/archives/3630425.html
- https://advisories.gitlab.com/pkg/golang/github.com/go-git/go-git/v5/CVE-2025-21613/
---

# go-git 参数注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LzDqApJnI7HXAu1aJp28ZpQy1MsMU_Mse0LUNd_JllKqhFRUGglMpYfkrm4DGPnqPcs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：go-git
- **收录日期**：2025-01-09
- **PoC 状态**：Not yet public

## 描述

go-git是go-git开源的一个用纯 Go 编写的高度可扩展的 git 实现库。 go-git v5.13之前版本存在参数注入漏洞，该漏洞源于存在参数注入漏洞，可能允许攻击者将任意值设置为git-upload-pack标志。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/go-git/go-git/security/advisories/GHSA-v725-9546-7q7m
- https://nvd.nist.gov/vuln/detail/CVE-2025-21613
- https://avd.aliyun.com/detail?id=AVD-2025-21613
- https://www.venustech.com.cn/new_type/aqtg/20250108/28271.html
- https://nic.seu.edu.cn/info/1047/1192.htm
- https://www.knowsafe.com/ti/info/0/992466
- https://www.anquanke.com/post/id/303354
- https://cn-sec.com/archives/3630425.html
- https://advisories.gitlab.com/pkg/golang/github.com/go-git/go-git/v5/CVE-2025-21613/
