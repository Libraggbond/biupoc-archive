---
title: 华夏 ERP /jshERP-boot/platformConfig/getPlatform/..;/..;/..;/jshERP-boot/user/getAllList 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: ''
product: 华夏ERP
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JEOZTZ92pFRNezPoL0ELapDNv17d0CXY0pZftCskxFkDKQww2B6EADaLniTai1F-6aY5FGGjXci3pw-w5IlK-EtjQQ6sZyoHjI4bNuYtMka_SJyfKiGrTbtR2uy-u0uMmtb0fvUekxEhLiaN0A
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/jshERP/jshERP%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135152304
- https://github.com/zan8in/wy876-POC/blob/main/%E5%8D%8E%E5%A4%8FERP/%E5%8D%8E%E5%A4%8FERPV3.3%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3093057.html
- https://zhuanlan.zhihu.com/p/637697219
- https://rivers.chaitin.cn/blog/cr6te1h0lne84lm7489g
- https://cn-sec.com/archives/3100792.html
- https://www.cnblogs.com/bokexiLu/p/18766204
- https://cn-sec.com/archives/1798444.html
- https://stack.chaitin.com/poc/detail/1033
- https://cn-sec.com/archives/2227494.html
---

# 华夏 ERP /jshERP-boot/platformConfig/getPlatform/..;/..;/..;/jshERP-boot/user/getAllList 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JEOZTZ92pFRNezPoL0ELapDNv17d0CXY0pZftCskxFkDKQww2B6EADaLniTai1F-6aY5FGGjXci3pw-w5IlK-EtjQQ6sZyoHjI4bNuYtMka_SJyfKiGrTbtR2uy-u0uMmtb0fvUekxEhLiaN0A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：华夏ERP
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

华夏ERP（现名管伊佳ERP）是一款面向中小企业的开源ERP系统，核心功能涵盖进销存、财务及生产管理，支持多设备同步与角色权限精细控制。华夏ERP以开源、灵活、功能全面的特点，为中小企业提供了高性价比的ERP解决方案，助力企业实现数字化转型。攻击者可通过构造特定请求（如访问/jsherp-boot/user/getalllist接口），绕过正常权限限制，直接获取系统用户列表及敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/jshERP/jshERP%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135152304
- https://github.com/zan8in/wy876-POC/blob/main/%E5%8D%8E%E5%A4%8FERP/%E5%8D%8E%E5%A4%8FERPV3.3%E5%AD%98%E5%9C%A8%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3093057.html
- https://zhuanlan.zhihu.com/p/637697219
- https://rivers.chaitin.cn/blog/cr6te1h0lne84lm7489g
- https://cn-sec.com/archives/3100792.html
- https://www.cnblogs.com/bokexiLu/p/18766204
- https://cn-sec.com/archives/1798444.html
- https://stack.chaitin.com/poc/detail/1033
- https://cn-sec.com/archives/2227494.html
