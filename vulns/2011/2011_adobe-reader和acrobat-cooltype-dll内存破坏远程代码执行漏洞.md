---
title: Adobe Reader和Acrobat CoolType.dll内存破坏远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: adobe
product: Reader
published: '2011-05-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g69pO9djxvxvxcToSV0Pbs7EaeJqNocOj5FpCHVVyH--0fY3XjhB6hIM4A2T1pkJzjeDQUXHA1x6k2RNd0MiAPyEqt6AIeq_lXuD7w0QRY2dE-pS3bzP5lk_27tEqQfx6yQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2010-2883
- https://zone.ci/aliyun/ali_nvd/214470.html
- http://www.linuxidc.com/Linux/2011-04/35122.htm
- https://zhuanlan.zhihu.com/p/459839256
- https://blog.csdn.net/weixin_30790841/article/details/95845504
- https://www1.szu.edu.cn/nc/view.asp?id=451
- https://bbs.kanxue.com/thread-251801-1.htm
- https://b1tg.github.io/post/cve-2010-2883-analysis/
- https://www.cnblogs.com/Taolaw/p/13823479.html
- https://vuldb.com/vuln/4175
---

# Adobe Reader和Acrobat CoolType.dll内存破坏远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g69pO9djxvxvxcToSV0Pbs7EaeJqNocOj5FpCHVVyH--0fY3XjhB6hIM4A2T1pkJzjeDQUXHA1x6k2RNd0MiAPyEqt6AIeq_lXuD7w0QRY2dE-pS3bzP5lk_27tEqQfx6yQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Reader
- **收录日期**：2011-05-04
- **PoC 状态**：Not yet public

## 描述

Adobe Reader是美国Adobe公司开发的一款优秀的PDF文档阅读软件。Acrobat是1993年推出针对企业、技术人员和创意专业人士的系列产品，使智能文档的传送和协作更为灵活、可靠和安全。 Adobe Reader和Acrobat的CoolType库中存在缓冲区溢出漏洞。远程攻击者可利用此漏洞在受影响应用程序中执行任意代码或造成拒绝服务（内存破坏）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2010-2883
- https://zone.ci/aliyun/ali_nvd/214470.html
- http://www.linuxidc.com/Linux/2011-04/35122.htm
- https://zhuanlan.zhihu.com/p/459839256
- https://blog.csdn.net/weixin_30790841/article/details/95845504
- https://www1.szu.edu.cn/nc/view.asp?id=451
- https://bbs.kanxue.com/thread-251801-1.htm
- https://b1tg.github.io/post/cve-2010-2883-analysis/
- https://www.cnblogs.com/Taolaw/p/13823479.html
- https://vuldb.com/vuln/4175
