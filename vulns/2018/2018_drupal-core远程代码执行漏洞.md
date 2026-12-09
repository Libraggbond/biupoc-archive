---
title: Drupal Core远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: drupal
product: Drupal
published: '2018-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OHmdceOHu5xEe_XepdDIS1LWbTaNb4tWTpSyGqSFpkeLdFBpOxR0jwvhDrsOuiSmRjvFIlrwbLYqlThc5Bw
references:
- https://blog.csdn.net/weixin_64551911/article/details/128355788
- https://zhuanlan.zhihu.com/p/446658514
- https://github.com/bakery312/Vulhub-Reproduce/blob/main/Drupal%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2018-7602.md
- https://www.secrss.com/articles/2380
- https://wlzx.cug.edu.cn/info/1087/2257.htm
- https://www.tenablecloud.cn/plugins/nessus/109041
- https://cloud.yovole.com/1936.html
- https://scanv.yunaq.com/news/5c6fe11f6c669529ec022ce5.html
- https://www.gsdzj.gov.cn/info/1033/12271.htm
- http://joker-vip.github.io/2021/07/14/Drupal%20Core%208%20PECL%20YAML%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E4%BB%BB%E6%84%8F%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2017-6920%EF%BC%89/
- https://blog.topsec.com.cn/drupal-core-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E9%A2%84%E8%AD%A6/
- https://ti.qianxin.com/uploads/2018/04/13/730d5fb65011036bda9a26841201a562.pdf
- https://www.sentinelone.com/vulnerability-database/cve-2020-13664/
- https://kylingit.com/blog/sa-core-2019-003-drupal-%E5%86%85%E6%A0%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://cloud.tencent.com/developer/article/1933681
- https://blog.csdn.net/limb0/article/details/107119538
- https://www.ksyun.com/cms/notice/195.html
- https://it.ruc.edu.cn/wlaq/36398dcac5874c73969612ce8f1661db.htm
- https://nvd.nist.gov/vuln/detail/cve-2018-7602
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/drupal-core-remote-code-execution-cve-2019-6340
- https://www.drupal.org/sa-core-2018-002
- https://www.exploit-db.com/exploits/44449
- https://www.drupal.org/sa-core-2018-004
---

# Drupal Core远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OHmdceOHu5xEe_XepdDIS1LWbTaNb4tWTpSyGqSFpkeLdFBpOxR0jwvhDrsOuiSmRjvFIlrwbLYqlThc5Bw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Drupal
- **收录日期**：2018-08-06
- **PoC 状态**：Not yet public

## 描述

Drupal是Drupal社区所维护的一套用PHP语言开发的免费、开源的内容管理系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/weixin_64551911/article/details/128355788
- https://zhuanlan.zhihu.com/p/446658514
- https://github.com/bakery312/Vulhub-Reproduce/blob/main/Drupal%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2018-7602.md
- https://www.secrss.com/articles/2380
- https://wlzx.cug.edu.cn/info/1087/2257.htm
- https://www.tenablecloud.cn/plugins/nessus/109041
- https://cloud.yovole.com/1936.html
- https://scanv.yunaq.com/news/5c6fe11f6c669529ec022ce5.html
- https://www.gsdzj.gov.cn/info/1033/12271.htm
- http://joker-vip.github.io/2021/07/14/Drupal%20Core%208%20PECL%20YAML%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E4%BB%BB%E6%84%8F%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2017-6920%EF%BC%89/
- https://blog.topsec.com.cn/drupal-core-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E9%A2%84%E8%AD%A6/
- https://ti.qianxin.com/uploads/2018/04/13/730d5fb65011036bda9a26841201a562.pdf
- https://www.sentinelone.com/vulnerability-database/cve-2020-13664/
- https://kylingit.com/blog/sa-core-2019-003-drupal-%E5%86%85%E6%A0%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://cloud.tencent.com/developer/article/1933681
- https://blog.csdn.net/limb0/article/details/107119538
- https://www.ksyun.com/cms/notice/195.html
- https://it.ruc.edu.cn/wlaq/36398dcac5874c73969612ce8f1661db.htm
- https://nvd.nist.gov/vuln/detail/cve-2018-7602
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/drupal-core-remote-code-execution-cve-2019-6340
- https://www.drupal.org/sa-core-2018-002
- https://www.exploit-db.com/exploits/44449
- https://www.drupal.org/sa-core-2018-004
