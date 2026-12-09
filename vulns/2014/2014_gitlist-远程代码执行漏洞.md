---
title: GitList 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: gitlist
product: GitList
published: '2014-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3uRJs70wQ_eE-Nut0dxV-cAzKOIgBsNhGBNn78KoT-F4nJfEpEbK7kmSKmeVqQxuUj8yR1Aj79B5H-o
references:
- https://github.com/vulhub/vulhub/blob/master/gitlist/CVE-2018-1000533/README.zh-cn.md
- https://blog.csdn.net/zy15667076526/article/details/111414502
- https://www.exploit-db.com/exploits/33929
- https://nvd.nist.gov/vuln/detail/CVE-2014-4511
- https://github.com/kacperszurek/exploits/blob/master/GitList/gitlist_unauthenticated_rce.py
- https://jckling.github.io/2020/05/09/Security/PentesterLab/CVE-2014-4511/index.html
- http://chybeta.github.io/2018/04/30/GitList-0-6-Unauthenticated-RCE-%E5%88%86%E6%9E%90/
- https://github.com/vulhub/vulhub/blob/master/gitlist/CVE-2018-1000533/README.md
- https://cloud.tencent.com/developer/article/2128553
- https://www.exploit-db.com/exploits/33990
---

# GitList 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3uRJs70wQ_eE-Nut0dxV-cAzKOIgBsNhGBNn78KoT-F4nJfEpEbK7kmSKmeVqQxuUj8yR1Aj79B5H-o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：GitList
- **收录日期**：2014-07-22
- **PoC 状态**：Not yet public

## 描述

GitList是一款基于PHP的开源Git仓库查看器，它能够实现匿名在线浏览版本控制系统源码仓库中的内容，并支持查看不同版本中的文件，提交历史和差异。 Gitlist 0.4.0及之前的版本中存在安全漏洞。远程攻击者可通过向blame、file、stats页面发送请求URI的文件名参数中的shell元字符利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/vulhub/vulhub/blob/master/gitlist/CVE-2018-1000533/README.zh-cn.md
- https://blog.csdn.net/zy15667076526/article/details/111414502
- https://www.exploit-db.com/exploits/33929
- https://nvd.nist.gov/vuln/detail/CVE-2014-4511
- https://github.com/kacperszurek/exploits/blob/master/GitList/gitlist_unauthenticated_rce.py
- https://jckling.github.io/2020/05/09/Security/PentesterLab/CVE-2014-4511/index.html
- http://chybeta.github.io/2018/04/30/GitList-0-6-Unauthenticated-RCE-%E5%88%86%E6%9E%90/
- https://github.com/vulhub/vulhub/blob/master/gitlist/CVE-2018-1000533/README.md
- https://cloud.tencent.com/developer/article/2128553
- https://www.exploit-db.com/exploits/33990
