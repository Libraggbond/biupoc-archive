---
title: 用友-移动系统管理 MA2.7 bsh.servlet.BshServlet 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 用友
product: 用友移动系统管理
published: '2023-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AGsVKzu4hmm9rAUbZBTYRI231mOXY1lI4RmrqsuKEsmoc6cwYpSuabnA6R1qTfMzlH33SVfedsThiImKmG9VrGNpT1i8ErbvmP9wvx4yEYkPlRJlCJl4Nk6MT0Px6WQAid-IFqOStQ
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-bsh.servlet.BshServlet-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/huangyongkang666/article/details/128612035
- https://www.cnblogs.com/rab3it/p/14843978.html
- https://cloud.tencent.com/developer/article/1843891
- https://cloud.baidu.com/article/2773587
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20bsh.servlet.BshServlet%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://www.youxia.org/%E5%85%B3%E4%BA%8E%E7%94%A8%E5%8F%8Bnc-beanshell%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E7%9A%84%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A/
- https://avd.aliyun.com/detail?id=AVD-2022-1158606
- https://www.modb.pro/db/190101
- https://cn-sec.com/archives/1750675.html
---

# 用友-移动系统管理 MA2.7 bsh.servlet.BshServlet 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AGsVKzu4hmm9rAUbZBTYRI231mOXY1lI4RmrqsuKEsmoc6cwYpSuabnA6R1qTfMzlH33SVfedsThiImKmG9VrGNpT1i8ErbvmP9wvx4yEYkPlRJlCJl4Nk6MT0Px6WQAid-IFqOStQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：用友移动系统管理
- **收录日期**：2023-12-26
- **PoC 状态**：Not yet public

## 描述

用友-移动系统管理 MA2.7 bsh.servlet.BshServlet 远程代码执行漏洞，在无需登陆系统的情况下，攻击者可通过BeanShell测试接口直接执行任意命令，恶意攻击者成功利用该漏洞可获得目标系统管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-bsh.servlet.BshServlet-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/huangyongkang666/article/details/128612035
- https://www.cnblogs.com/rab3it/p/14843978.html
- https://cloud.tencent.com/developer/article/1843891
- https://cloud.baidu.com/article/2773587
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20bsh.servlet.BshServlet%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://www.youxia.org/%E5%85%B3%E4%BA%8E%E7%94%A8%E5%8F%8Bnc-beanshell%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E7%9A%84%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A/
- https://avd.aliyun.com/detail?id=AVD-2022-1158606
- https://www.modb.pro/db/190101
- https://cn-sec.com/archives/1750675.html
