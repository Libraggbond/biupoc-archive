---
title: 用友U8 渠道管理(高级版) download.jsp 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 渠道管理 高级版
published: '2025-08-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RqFET_u3bKGMlvrBM70FMq6NC-Wnvoymx1GARGh5vCp_ePdAutloFcRoWlGy884_JUEIXZg9yfH1Fo5z2IGYBBxT9kLAhwSowM_Wl8WzTizlyZ-_rqHI1_XBHaG75Q
references:
- https://github.com/zan8in/wy876-POC
- https://blog.csdn.net/qq_39573664/article/details/135770215
- https://stack.chaitin.com/tool/detail/1232
- https://www.mhtsec.com/347/
- https://www.cnblogs.com/pursue-security/p/17775852.html
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
- https://www.hws.com/help/tech/1915.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8%E7%B3%BB%E7%BB%9Ftaskmanager_login%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2025-1795887
- https://www.cnvd.org.cn/flaw/show/CNVD-2023-58024
- https://www.secrss.com/articles/59147
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://www.cnblogs.com/pursue-security/p/17685261.html
- https://www.ufida168.com/case_detail/3694.html
- https://stack.chaitin.com/techblog/detail/157
- https://gitee.com/hxyue/POC1
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fajaxgetborrowdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/309/
- https://github.com/Nriver/wy876-POC
---

# 用友U8 渠道管理(高级版) download.jsp 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RqFET_u3bKGMlvrBM70FMq6NC-Wnvoymx1GARGh5vCp_ePdAutloFcRoWlGy884_JUEIXZg9yfH1Fo5z2IGYBBxT9kLAhwSowM_Wl8WzTizlyZ-_rqHI1_XBHaG75Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 渠道管理 高级版
- **收录日期**：2025-08-04
- **PoC 状态**：Not yet public

## 描述

用友U8渠道管理（高级版）的download.jsp页面存在SQL注入漏洞，该漏洞允许攻击者通过输入特制的恶意SQL语句操控后端数据库。通过该漏洞，攻击者可能获取未授权的数据访问权限，导致敏感信息泄露、数据篡改或数据库的完整性受到威胁。此类攻击可以使攻击者执行任意SQL命令，影响系统的安全性。因此，建议及时修复该漏洞，采用参数化查询或存储过程等安全编码实践，以增强系统的安全防护能力。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC
- https://blog.csdn.net/qq_39573664/article/details/135770215
- https://stack.chaitin.com/tool/detail/1232
- https://www.mhtsec.com/347/
- https://www.cnblogs.com/pursue-security/p/17775852.html
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
- https://www.hws.com/help/tech/1915.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8%E7%B3%BB%E7%BB%9Ftaskmanager_login%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2025-1795887
- https://www.cnvd.org.cn/flaw/show/CNVD-2023-58024
- https://www.secrss.com/articles/59147
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://www.cnblogs.com/pursue-security/p/17685261.html
- https://www.ufida168.com/case_detail/3694.html
- https://stack.chaitin.com/techblog/detail/157
- https://gitee.com/hxyue/POC1
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fajaxgetborrowdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/309/
- https://github.com/Nriver/wy876-POC
