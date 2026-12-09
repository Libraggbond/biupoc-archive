---
title: PHP Smarty smarty_internal_runtime_codeframe 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: php
product: PHP
published: '2018-01-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sAoost0Wx7wiKBwwnXUx2gZHqxtFhW4SI3E0InHzemcQUe4L85YaOEoCHBfPYLPWom26p3-nBHoLnTV5IP_iQjekcMi5NI08OdGtdohEd-w82wmb0z5-HqGS7E4
references:
- https://avd.aliyun.com/detail?id=AVD-2017-1000480
- https://cloud.tencent.cn/developer/article/1939281
- https://zhuanlan.zhihu.com/p/501811049
- https://www.cnblogs.com/congyou/p/19022559
- https://blog.csdn.net/weixin_28801391/article/details/116530419
- https://security.zone.ci/aliyun/ali_nvd/101799.html
- http://chybeta.github.io/2018/01/23/CVE-2017-1000480-Smarty-3-1-32-php%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://blog.spoock.com/2018/03/06/Smartyty-RCE-Analysis/
- https://www.venustech.com.cn/new_type/aqtg/20210226/22409.html
- https://www.cnblogs.com/jinyanshenxing/p/15832670.html
- https://cloud.tencent.com/developer/article/2283067
- https://www.sentinelone.com/vulnerability-database/cve-2021-26120/
- https://srcincite.io/advisories/src-2021-0010/
- https://nvd.nist.gov/vuln/detail/CVE-2021-26120
- https://exchange.xforce.ibmcloud.com/vulnerabilities/197150
- https://github.com/smarty-php/smarty/security/advisories/GHSA-4rmg-292m-wg3w
- https://www.sangfor.com/blog/cybersecurity/php-smarty-sandbox-escape-vulnerability-cve-2021-26119
---

# PHP Smarty smarty_internal_runtime_codeframe 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sAoost0Wx7wiKBwwnXUx2gZHqxtFhW4SI3E0InHzemcQUe4L85YaOEoCHBfPYLPWom26p3-nBHoLnTV5IP_iQjekcMi5NI08OdGtdohEd-w82wmb0z5-HqGS7E4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2018-01-04
- **PoC 状态**：Not yet public

## 描述

New Digital Group Smarty是New Digital Group公司的的一款使用PHP语言编写的模板引擎。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2017-1000480
- https://cloud.tencent.cn/developer/article/1939281
- https://zhuanlan.zhihu.com/p/501811049
- https://www.cnblogs.com/congyou/p/19022559
- https://blog.csdn.net/weixin_28801391/article/details/116530419
- https://security.zone.ci/aliyun/ali_nvd/101799.html
- http://chybeta.github.io/2018/01/23/CVE-2017-1000480-Smarty-3-1-32-php%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://blog.spoock.com/2018/03/06/Smartyty-RCE-Analysis/
- https://www.venustech.com.cn/new_type/aqtg/20210226/22409.html
- https://www.cnblogs.com/jinyanshenxing/p/15832670.html
- https://cloud.tencent.com/developer/article/2283067
- https://www.sentinelone.com/vulnerability-database/cve-2021-26120/
- https://srcincite.io/advisories/src-2021-0010/
- https://nvd.nist.gov/vuln/detail/CVE-2021-26120
- https://exchange.xforce.ibmcloud.com/vulnerabilities/197150
- https://github.com/smarty-php/smarty/security/advisories/GHSA-4rmg-292m-wg3w
- https://www.sangfor.com/blog/cybersecurity/php-smarty-sandbox-escape-vulnerability-cve-2021-26119
