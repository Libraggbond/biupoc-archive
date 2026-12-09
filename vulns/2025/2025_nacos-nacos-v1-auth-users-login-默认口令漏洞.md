---
title: Nacos /nacos/v1/auth/users/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: alibaba
product: Nacos
published: '2025-09-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O2HQVuMSp76DV26LfUjwQ0cpI_dZcpxA3OR8QJxuScnGIziEBNa0OS4Vicu5c9du3HmdLqY7oKXdKDeS2rFvESXVUnucWooS3cQ
references:
- https://www.cnblogs.com/Hi-blog/p/nacos-authentication-bypass.html
- https://comate.baidu.com/zh/page/pelztgp8wvk
- https://noa.pages.dev/posts/web_security/nacos_vul_summary/
- https://nacos.io/blog/faq/nacos-user-question-history15641/
- https://cloud.tencent.com/developer/article/2457838
- https://blog.csdn.net/m0_52985087/article/details/136879673
- https://nacos.io/blog/faq/nacos-user-question-history11851/
- https://www.secevery.com/toAticleInfo?id=b04314aeebbf97d4b2da5095e4de48a0
- https://zhuanlan.zhihu.com/p/384858889
- https://github.com/alibaba/nacos/issues/3720
- https://github.com/alibaba/nacos/issues/4593
- https://nacos.io/blog/faq/nacos-user-question-history16278/
- http://www.bmth666.cn/2023/06/01/Nacos%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/index.html
- https://www.cnblogs.com/spmonkey/p/17504263.html
- https://voidba.com/blog/Nacos%E9%BB%98%E8%AE%A4secret.key%20%E9%85%8D%E7%BD%AE%E4%B8%8D%E5%BD%93%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E
- https://whoopscs.com/posts/nacos-vuln-list/
- https://github.com/alibaba/nacos/issues/4701
- https://nvd.nist.gov/vuln/detail/CVE-2021-29441
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/nacos-auth-bypass.yaml
- https://www.tenable.com/plugins/nessus/154416
---

# Nacos /nacos/v1/auth/users/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O2HQVuMSp76DV26LfUjwQ0cpI_dZcpxA3OR8QJxuScnGIziEBNa0OS4Vicu5c9du3HmdLqY7oKXdKDeS2rFvESXVUnucWooS3cQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Nacos
- **收录日期**：2025-09-05
- **PoC 状态**：Not yet public

## 描述

Nacos 是构建云原生应用的动态服务发现、配置管理和服务管理的平台。&nbsp;Nacos 存在默认口令漏洞，攻击者可利用 nacos:nacos 控制 Nacos，使用管理员权限操作核心的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/Hi-blog/p/nacos-authentication-bypass.html
- https://comate.baidu.com/zh/page/pelztgp8wvk
- https://noa.pages.dev/posts/web_security/nacos_vul_summary/
- https://nacos.io/blog/faq/nacos-user-question-history15641/
- https://cloud.tencent.com/developer/article/2457838
- https://blog.csdn.net/m0_52985087/article/details/136879673
- https://nacos.io/blog/faq/nacos-user-question-history11851/
- https://www.secevery.com/toAticleInfo?id=b04314aeebbf97d4b2da5095e4de48a0
- https://zhuanlan.zhihu.com/p/384858889
- https://github.com/alibaba/nacos/issues/3720
- https://github.com/alibaba/nacos/issues/4593
- https://nacos.io/blog/faq/nacos-user-question-history16278/
- http://www.bmth666.cn/2023/06/01/Nacos%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/index.html
- https://www.cnblogs.com/spmonkey/p/17504263.html
- https://voidba.com/blog/Nacos%E9%BB%98%E8%AE%A4secret.key%20%E9%85%8D%E7%BD%AE%E4%B8%8D%E5%BD%93%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E
- https://whoopscs.com/posts/nacos-vuln-list/
- https://github.com/alibaba/nacos/issues/4701
- https://nvd.nist.gov/vuln/detail/CVE-2021-29441
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/nacos-auth-bypass.yaml
- https://www.tenable.com/plugins/nessus/154416
