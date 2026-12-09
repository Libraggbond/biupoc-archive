---
title: oa_system 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: oa_system
published: '2025-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/foZ_ZCJzt86jXIgSHNKTgnFd5f-F47CA9AdblvgS28Q42cutLGguzP1nMv0P9h8
references:
- https://github.com/hackoadmin/POC2/blob/main/%E4%BF%A1%E5%91%BCOA/%E4%BF%A1%E5%91%BCOA%E7%B3%BB%E7%BB%9Findex%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://developer.volcengine.com/articles/7381514982074089510
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-75214
- https://blog.vackbot.com/archives/mou-oa-xi-tong-wei-shou-quan-sql-zhu-ru-lou-dong-fen-xi
- https://www.yijinglab.com/specialized/20241106164656
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/kgty/p/18496312
- http://myblog.ac.cn/archives/2022-08-10-10-53-26
- https://wiki.shikangsi.com/post/share/789dad54-851b-4ec6-a1f6-11271e30db71
- https://novysodope.github.io/2020/12/15/44/
- https://avd.aliyun.com/detail?id=AVD-2020-18019
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA%E7%B3%BB%E7%BB%9FQCPES.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cve.imfht.com/detail/CVE-2025-1958
- https://app.opencve.io/cve/?vendor=aaluoxiang&product=oa_system
---

# oa_system 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/foZ_ZCJzt86jXIgSHNKTgnFd5f-F47CA9AdblvgS28Q42cutLGguzP1nMv0P9h8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：oa_system
- **收录日期**：2025-03-07
- **PoC 状态**：Not yet public

## 描述

oa_system是aaluoxiang个人开发者的一个面向组织的日常运作和管理，员工及管理者使用的应用系统。 oa_system 1.0版本存在注入漏洞，该漏洞源于存在SQL注入问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/hackoadmin/POC2/blob/main/%E4%BF%A1%E5%91%BCOA/%E4%BF%A1%E5%91%BCOA%E7%B3%BB%E7%BB%9Findex%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://developer.volcengine.com/articles/7381514982074089510
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-75214
- https://blog.vackbot.com/archives/mou-oa-xi-tong-wei-shou-quan-sql-zhu-ru-lou-dong-fen-xi
- https://www.yijinglab.com/specialized/20241106164656
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/kgty/p/18496312
- http://myblog.ac.cn/archives/2022-08-10-10-53-26
- https://wiki.shikangsi.com/post/share/789dad54-851b-4ec6-a1f6-11271e30db71
- https://novysodope.github.io/2020/12/15/44/
- https://avd.aliyun.com/detail?id=AVD-2020-18019
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA%E7%B3%BB%E7%BB%9FQCPES.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cve.imfht.com/detail/CVE-2025-1958
- https://app.opencve.io/cve/?vendor=aaluoxiang&product=oa_system
