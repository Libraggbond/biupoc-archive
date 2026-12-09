---
title: Apache Struts 2 输入验证错误漏洞
cve: ''
severity: 严重
type: 其他
vendor: apache
product: Apache Struts 2
published: '2017-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Fjw6Mk_7iwS5-dAvGnmhlnWtC6UDrUJXxoAIdYkgQXhjpxu6RGbAGI8sj7bztJM7FjQ5MEVSahjx6cudG4gZhp8YIQ
references:
- https://www.hkcert.org/tc/security-bulletin/apache-struts-2-dynamic-method-invocation-dmi-input-validation-vulnerability
- https://www.cnblogs.com/mt0u/p/16138615.html
- https://www.anquanke.com/post/id/266386
- https://zone.huoxian.cn/d/1239-apache-struts2
- https://www.secrss.com/articles/24780
- https://cloud.tencent.com/developer/article/2101122
- https://blog.csdn.net/weixin_66717977/article/details/129694087
- https://developer.aliyun.com/article/1160434
- https://su18.org/post/struts2-1/
- https://stack.chaitin.com/vuldb/detail/d46550fc-f6ea-4432-a40c-e9566d943779
- https://rivers.chaitin.cn/blog/cqctcip0lne9n03rn270
- https://xygeni.io/zh-CN/blog/understanding-cve-2023-50164-exploit/
- https://cve.imfht.com/detail/CVE-2017-5638
- https://stack.chaitin.com/vuldb/detail/5b26263e-d1d8-4479-a672-ee2fa39c4354
- https://www.cnblogs.com/JsuBaron/p/16278246.html
- https://security.snyk.io/vuln/SNYK-JAVA-ORGAPACHESTRUTS-30042
- https://nvd.nist.gov/vuln/detail/cve-2017-5638
- https://www.dynatrace.com/news/blog/the-anatomy-of-broken-apache-struts-2-a-technical-deep-dive-into-cve-2024-53677/
---

# Apache Struts 2 输入验证错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fjw6Mk_7iwS5-dAvGnmhlnWtC6UDrUJXxoAIdYkgQXhjpxu6RGbAGI8sj7bztJM7FjQ5MEVSahjx6cudG4gZhp8YIQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：Apache Struts 2
- **收录日期**：2017-03-11
- **PoC 状态**：Not yet public

## 描述

Apache Struts 2是美国阿帕奇（Apache）基金会的一个用于开发Java EE网络应用程序的开放源代码网页应用程序架构。 Apache Struts 2 2.3.32之前的2 2.3.x版本和2.5.10.1之前的2.5.x版本中的Jakarta Multipart解析器存在输入验证错误漏洞，该漏洞源于程序没有正确处理文件上传。远程攻击者可借助带有＃cmd=字符串的特制Content-Type HTTP头利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hkcert.org/tc/security-bulletin/apache-struts-2-dynamic-method-invocation-dmi-input-validation-vulnerability
- https://www.cnblogs.com/mt0u/p/16138615.html
- https://www.anquanke.com/post/id/266386
- https://zone.huoxian.cn/d/1239-apache-struts2
- https://www.secrss.com/articles/24780
- https://cloud.tencent.com/developer/article/2101122
- https://blog.csdn.net/weixin_66717977/article/details/129694087
- https://developer.aliyun.com/article/1160434
- https://su18.org/post/struts2-1/
- https://stack.chaitin.com/vuldb/detail/d46550fc-f6ea-4432-a40c-e9566d943779
- https://rivers.chaitin.cn/blog/cqctcip0lne9n03rn270
- https://xygeni.io/zh-CN/blog/understanding-cve-2023-50164-exploit/
- https://cve.imfht.com/detail/CVE-2017-5638
- https://stack.chaitin.com/vuldb/detail/5b26263e-d1d8-4479-a672-ee2fa39c4354
- https://www.cnblogs.com/JsuBaron/p/16278246.html
- https://security.snyk.io/vuln/SNYK-JAVA-ORGAPACHESTRUTS-30042
- https://nvd.nist.gov/vuln/detail/cve-2017-5638
- https://www.dynatrace.com/news/blog/the-anatomy-of-broken-apache-struts-2-a-technical-deep-dive-into-cve-2024-53677/
