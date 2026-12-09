---
title: Drupal Restful API 远程代码执行漏洞
cve: ''
severity: 高危
type: 逻辑漏洞
vendor: drupal
product: Drupal
published: '2019-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LeAzewd011jIxdlad1ldAv2nnA-I8M5D7pPCp3DifvXpF3Bu27BHI-3Ct_R64Y8i93McLrTqQ-ZTFdwghiGJeN0k73Xu6A
references:
- https://avd.aliyun.com/detail?id=AVD-2019-6340
- https://scanv.yunaq.com/news/5c6fe11f6c669529ec022ce5.html
- https://stack.chaitin.com/vuldb/detail/e8817a93-7bdd-4652-bb21-b20cbe442520
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Drupal/%EF%BC%88CVE-2019-6340%EF%BC%89Drupal%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://cloud.tencent.com/developer/article/1933681
- https://nosec.org/m/share/2270.html
- https://blog.csdn.net/m0_55563900/article/details/115797908
- https://www.modb.pro/db/75745
- https://kylingit.com/blog/sa-core-2019-003-drupal-%E5%86%85%E6%A0%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://www.acunetix.com/vulnerabilities/web/drupal-rest-remote-code-execution/
- https://www.drupal.org/sa-core-2019-003
- https://www.exploit-db.com/exploits/46459
- https://www.rapid7.com/blog/post/2019/02/21/cve-2019-6340-drupal-core-remote-code-execution-what-you-need-to-know/
- https://blog.lexfo.fr/drupal8-rce.html
---

# Drupal Restful API 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LeAzewd011jIxdlad1ldAv2nnA-I8M5D7pPCp3DifvXpF3Bu27BHI-3Ct_R64Y8i93McLrTqQ-ZTFdwghiGJeN0k73Xu6A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：逻辑漏洞
- **影响产品**：Drupal
- **收录日期**：2019-02-22
- **PoC 状态**：Not yet public

## 描述

某些字段类型无法在8.5.11之前的Drupal 8.5.x和8.6.10之前的Drupal 8.6.x中正确地清理非格式源中的数据。在某些情况下，这可能导致任意PHP代码执行。如果满足下列条件之一，则站点仅受此影响：站点启用了Drupal 8核心RESTful Web服务（休息）模块并允许PATCH或POST请求，或者站点启用了另一个Web服务模块，如JSON ：Drupal 8中的API，或Drupal 7中的服务或RESTful Web服务。（注意：Drupal 7服务模块本身不需要更新，但如果使用服务，您应该应用与此通报相关的其他贡献更新。）<br>

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2019-6340
- https://scanv.yunaq.com/news/5c6fe11f6c669529ec022ce5.html
- https://stack.chaitin.com/vuldb/detail/e8817a93-7bdd-4652-bb21-b20cbe442520
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Drupal/%EF%BC%88CVE-2019-6340%EF%BC%89Drupal%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://cloud.tencent.com/developer/article/1933681
- https://nosec.org/m/share/2270.html
- https://blog.csdn.net/m0_55563900/article/details/115797908
- https://www.modb.pro/db/75745
- https://kylingit.com/blog/sa-core-2019-003-drupal-%E5%86%85%E6%A0%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://www.acunetix.com/vulnerabilities/web/drupal-rest-remote-code-execution/
- https://www.drupal.org/sa-core-2019-003
- https://www.exploit-db.com/exploits/46459
- https://www.rapid7.com/blog/post/2019/02/21/cve-2019-6340-drupal-core-remote-code-execution-what-you-need-to-know/
- https://blog.lexfo.fr/drupal8-rce.html
