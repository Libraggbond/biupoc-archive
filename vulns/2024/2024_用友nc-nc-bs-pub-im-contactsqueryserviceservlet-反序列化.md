---
title: 用友NC nc.bs.pub.im.ContactsQueryServiceServlet 反序列化
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2024-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Bn04oQSuxHCCVf48FxyzHOVhpCcBu3nVPS9axM7eJFcrjylQ84yNbb_0I3c-jp9fhnF0IkvCpnclXNCpGHn1kOI7PnwBnK90ElVsf6rrAcsyTUXXnQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3ConfigResourceServlet%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E6%BC%8F%E6%B4%9E.md
- https://hackeyes.github.io/2021/04/16/%E7%94%A8%E5%8F%8BNC%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8Bnc/%E7%94%A8%E5%8F%8Bnc%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/yysfa/p/17414084.html
- https://blog.nsfocus.net/nc/
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://mrxn.net/jswz/yonyou-nc-ContactsQueryServiceServlet-rce.html
- https://cn-sec.com/archives/5125329.html
- https://jeyiuwai.pages.dev/posts/0-day-%E6%8C%96%E6%8E%98%E7%94%A8%E5%8F%8B-nc-modelhandleservlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://github.com/tzwlhack/Vulnerability/blob/main/%E7%94%A8%E5%8F%8BNC%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C.md
---

# 用友NC nc.bs.pub.im.ContactsQueryServiceServlet 反序列化

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bn04oQSuxHCCVf48FxyzHOVhpCcBu3nVPS9axM7eJFcrjylQ84yNbb_0I3c-jp9fhnF0IkvCpnclXNCpGHn1kOI7PnwBnK90ElVsf6rrAcsyTUXXnQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2024-04-25
- **PoC 状态**：Not yet public

## 描述

用友NC nc.bs.pub.im.ContactsQueryServiceServlet反序列化漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3ConfigResourceServlet%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E6%BC%8F%E6%B4%9E.md
- https://hackeyes.github.io/2021/04/16/%E7%94%A8%E5%8F%8BNC%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8Bnc/%E7%94%A8%E5%8F%8Bnc%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/yysfa/p/17414084.html
- https://blog.nsfocus.net/nc/
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://mrxn.net/jswz/yonyou-nc-ContactsQueryServiceServlet-rce.html
- https://cn-sec.com/archives/5125329.html
- https://jeyiuwai.pages.dev/posts/0-day-%E6%8C%96%E6%8E%98%E7%94%A8%E5%8F%8B-nc-modelhandleservlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://github.com/tzwlhack/Vulnerability/blob/main/%E7%94%A8%E5%8F%8BNC%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C.md
