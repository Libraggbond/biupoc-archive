---
title: Seacms 6.54 search.php 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: SEACMS
published: '2023-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lpmM8mlYyZOQF8huK0R7cbYDDVMHw9YC2x6MU57RbLKh9CI9vTPBSPiGj8efdYA888yVqRkvLmYGdsCuoCoeNLnSLyGt73lJ2VQ
references:
- https://cyc1e183.github.io/2018/12/20/Seacms-6-54-6-55-%E4%BB%BB%E6%84%8F%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Seacms/Seacms%20V6.54%20%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/tr1ple/p/11100975.html
- https://cn-sec.com/archives/2298124.html
- https://foxgrin.github.io/posts/10257/
- https://security.zone.ci/aliyun/ali_nonvd/243600.html
- https://github.com/SecWiki/CMS-Hunter/blob/master/seacms/seacms6.54%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/seacms6.54.md
- https://cloud.tencent.com/developer/news/10441
- https://www.cnblogs.com/zhaijiahui/p/7648350.html
- https://github.com/jiangsir404/PHP-code-audit/blob/master/seacms/seacms%20%E5%A4%9A%E4%B8%AA%E7%89%88%E6%9C%AC%E7%9A%84%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E6%80%BB%E7%BB%93(search.php).md
---

# Seacms 6.54 search.php 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lpmM8mlYyZOQF8huK0R7cbYDDVMHw9YC2x6MU57RbLKh9CI9vTPBSPiGj8efdYA888yVqRkvLmYGdsCuoCoeNLnSLyGt73lJ2VQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：SEACMS
- **收录日期**：2023-01-05
- **PoC 状态**：Not yet public

## 描述

Seacms 6.54 search.php 存在远程代码执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cyc1e183.github.io/2018/12/20/Seacms-6-54-6-55-%E4%BB%BB%E6%84%8F%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Seacms/Seacms%20V6.54%20%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/tr1ple/p/11100975.html
- https://cn-sec.com/archives/2298124.html
- https://foxgrin.github.io/posts/10257/
- https://security.zone.ci/aliyun/ali_nonvd/243600.html
- https://github.com/SecWiki/CMS-Hunter/blob/master/seacms/seacms6.54%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C/seacms6.54.md
- https://cloud.tencent.com/developer/news/10441
- https://www.cnblogs.com/zhaijiahui/p/7648350.html
- https://github.com/jiangsir404/PHP-code-audit/blob/master/seacms/seacms%20%E5%A4%9A%E4%B8%AA%E7%89%88%E6%9C%AC%E7%9A%84%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E6%80%BB%E7%BB%93(search.php).md
