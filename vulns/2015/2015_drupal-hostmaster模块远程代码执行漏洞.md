---
title: Drupal Hostmaster模块远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: drupal
product: Drupal
published: '2015-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GU4WDEbB7t5XLQqzm1Rbzo2iW5ADWMXNkMLZWEkBy6vUcmNBV4mmWcv0w6fnOmsOqydBtDxOwCV-jkVZtB7ocI8tir75d-yz5KQ
references:
- http://zone.ci/vulns/ys/311331.html
- https://blog.csdn.net/weixin_64551911/article/details/128355788
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Drupal/%EF%BC%88CVE-2019-6340%EF%BC%89Drupal%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://avd.aliyun.com/detail?id=AVD-2019-6340
- https://ultramangaia.github.io/blog/2018/Drupal-Drupalgeddon-2-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90-CVE-2018-7600.html
- https://github.com/SecWiki/CMS-Hunter/blob/master/Drupal/Drupal%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2017-6920)/README.md
- https://cve.imfht.com/detail/CVE-2012-2708
- https://cloud.tencent.com/developer/article/1933681
- https://zhuanlan.zhihu.com/p/661872860
- https://www.cnblogs.com/paku/p/14750876.html
---

# Drupal Hostmaster模块远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GU4WDEbB7t5XLQqzm1Rbzo2iW5ADWMXNkMLZWEkBy6vUcmNBV4mmWcv0w6fnOmsOqydBtDxOwCV-jkVZtB7ocI8tir75d-yz5KQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Drupal
- **收录日期**：2015-08-19
- **PoC 状态**：Not yet public

## 描述

Drupal是Drupal社区所维护的一套用PHP语言开发的免费、开源的内容管理系统。Hostmaster（又名Aegir）是其中的一个管理Drupal站点的模块。 Drupal Hostmaster模块6.x-2.4之前6.x-2.x版本和7.x-3.0-beta2之前7.x-3.x版本中存在安全漏洞，该漏洞源于程序没有限制写入用于托管网站的Apache vhost文件的代码的执行。远程攻击者可借助特制的文件利用该漏洞执行任意PHP命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://zone.ci/vulns/ys/311331.html
- https://blog.csdn.net/weixin_64551911/article/details/128355788
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Drupal/%EF%BC%88CVE-2019-6340%EF%BC%89Drupal%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://avd.aliyun.com/detail?id=AVD-2019-6340
- https://ultramangaia.github.io/blog/2018/Drupal-Drupalgeddon-2-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90-CVE-2018-7600.html
- https://github.com/SecWiki/CMS-Hunter/blob/master/Drupal/Drupal%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2017-6920)/README.md
- https://cve.imfht.com/detail/CVE-2012-2708
- https://cloud.tencent.com/developer/article/1933681
- https://zhuanlan.zhihu.com/p/661872860
- https://www.cnblogs.com/paku/p/14750876.html
