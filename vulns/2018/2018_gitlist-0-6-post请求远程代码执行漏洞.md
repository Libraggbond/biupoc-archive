---
title: GitList <= 0.6 POST请求远程代码执行漏洞
cve: ''
severity: 严重
type: 其他
vendor: gitlist
product: GitList
published: '2018-06-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mLXN4nCCMNaTNCVQTXuA4_0kIxnmru1k7BPsVddhjZo94TImYDIilQrDUKZlar6T7CBdnFFnTmloq8IFHnY2o0jgf-1olSH-LWP9gw
references:
- https://github.com/vulhub/vulhub/blob/master/gitlist/CVE-2018-1000533/README.md
- https://www.exploit-db.com/exploits/44548
- http://chybeta.github.io/2018/04/30/GitList-0-6-Unauthenticated-RCE-%E5%88%86%E6%9E%90/
- https://blog.csdn.net/zy15667076526/article/details/111414502
- https://github.com/bakery312/Vulhub-Reproduce/blob/main/Gitlist%200.6.0%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2018-1000533.md
- https://nvd.nist.gov/vuln/detail/CVE-2018-1000533
- https://www.rapid7.com/db/modules/exploit/multi/http/gitlist_arg_injection/
- https://github.com/klaussilveira/gitlist/commit/87b8c26b023c3fc37f0796b14bb13710f397b322
---

# GitList <= 0.6 POST请求远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mLXN4nCCMNaTNCVQTXuA4_0kIxnmru1k7BPsVddhjZo94TImYDIilQrDUKZlar6T7CBdnFFnTmloq8IFHnY2o0jgf-1olSH-LWP9gw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：GitList
- **收录日期**：2018-06-27
- **PoC 状态**：Not yet public

## 描述

klaussilveira GitList 是一个使用 PHP 语言编写的具有图形化界面的Git存储库查看器，它支持与多个Git存储库进行交互、支持使用浏览器查看存储库。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/vulhub/vulhub/blob/master/gitlist/CVE-2018-1000533/README.md
- https://www.exploit-db.com/exploits/44548
- http://chybeta.github.io/2018/04/30/GitList-0-6-Unauthenticated-RCE-%E5%88%86%E6%9E%90/
- https://blog.csdn.net/zy15667076526/article/details/111414502
- https://github.com/bakery312/Vulhub-Reproduce/blob/main/Gitlist%200.6.0%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2018-1000533.md
- https://nvd.nist.gov/vuln/detail/CVE-2018-1000533
- https://www.rapid7.com/db/modules/exploit/multi/http/gitlist_arg_injection/
- https://github.com/klaussilveira/gitlist/commit/87b8c26b023c3fc37f0796b14bb13710f397b322
