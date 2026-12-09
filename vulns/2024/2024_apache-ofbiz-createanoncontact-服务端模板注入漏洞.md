---
title: Apache OFBiz createAnonContact 服务端模板注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: apache
product: Apache OFBiz
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fJqGOvERFGVTkLkzMJLndkcmk5qXh82lqZHtzXUwHe14qOMBIeMu_X9gL0ErPgKcL8UFw0LcmWgEqNT0ncXx9wLy0MC2tc46uRjGKx3zkbAcIsO_Xw
references:
- https://www.secrss.com/articles/76460
- https://zhuanlan.zhihu.com/p/30171765218
- https://it.shanghaitech.edu.cn/2025/0310/c8406a1108089/page.htm
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:APACHE:OFBIZ-CRTANON-SSTI.html
- https://lists.apache.org/thread/prb48ztk01bflyyjbl6p56wlcc1n5sz7?utm_source=feedly
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/framework/Apache-OfBiz-%E6%9C%8D%E5%8A%A1%E5%99%A8%E7%AB%AF%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5-SSTI.md
- https://blog.csdn.net/C20220511/article/details/146253410
- https://avd.aliyun.com/product?prod=ofbiz
- https://nic.seu.edu.cn/info/1047/1182.htm
- https://www.jscfa.edu.cn/zhxyzx/2025/0416/c2073a35774/page.htm
---

# Apache OFBiz createAnonContact 服务端模板注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fJqGOvERFGVTkLkzMJLndkcmk5qXh82lqZHtzXUwHe14qOMBIeMu_X9gL0ErPgKcL8UFw0LcmWgEqNT0ncXx9wLy0MC2tc46uRjGKx3zkbAcIsO_Xw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：Apache OFBiz
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Apache OFBiz 中存在一个服务器端模板注入漏洞。该漏洞是由于应用程序对用户提供的数据的验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/76460
- https://zhuanlan.zhihu.com/p/30171765218
- https://it.shanghaitech.edu.cn/2025/0310/c8406a1108089/page.htm
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:APACHE:OFBIZ-CRTANON-SSTI.html
- https://lists.apache.org/thread/prb48ztk01bflyyjbl6p56wlcc1n5sz7?utm_source=feedly
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/framework/Apache-OfBiz-%E6%9C%8D%E5%8A%A1%E5%99%A8%E7%AB%AF%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5-SSTI.md
- https://blog.csdn.net/C20220511/article/details/146253410
- https://avd.aliyun.com/product?prod=ofbiz
- https://nic.seu.edu.cn/info/1047/1182.htm
- https://www.jscfa.edu.cn/zhxyzx/2025/0416/c2073a35774/page.htm
