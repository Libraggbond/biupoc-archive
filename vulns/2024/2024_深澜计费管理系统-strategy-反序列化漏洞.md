---
title: 深澜计费管理系统 strategy 反序列化漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: 深澜计费管理系统
published: '2024-07-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZlagZZti_fvYIRjtcmt2vFcR9oweYIGgkIQJhBlk5IV39bP5h5o-CdmBxlHRpP1BKQXswyk7reaJjODVVW-jj4d65k85suQ3DcM17z0Dog
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B7%B1%E6%BE%9C%E8%AE%A1%E8%B4%B9%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B7%B1%E6%BE%9C%E8%AE%A1%E8%B4%B9%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fstrategy%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7707.html
- https://cn-sec.com/archives/3023334.html
- https://wiki.shikangsi.com/list/wiki/?page=48
- https://www.tutusec.com/page/15?orderby=views
---

# 深澜计费管理系统 strategy 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZlagZZti_fvYIRjtcmt2vFcR9oweYIGgkIQJhBlk5IV39bP5h5o-CdmBxlHRpP1BKQXswyk7reaJjODVVW-jj4d65k85suQ3DcM17z0Dog) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：深澜计费管理系统
- **收录日期**：2024-07-27
- **PoC 状态**：Not yet public

## 描述

深澜计费管理系统存在反序列化漏洞，该漏洞是由于strategy接口对用户发送的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%B7%B1%E6%BE%9C%E8%AE%A1%E8%B4%B9%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B7%B1%E6%BE%9C%E8%AE%A1%E8%B4%B9%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fstrategy%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7707.html
- https://cn-sec.com/archives/3023334.html
- https://wiki.shikangsi.com/list/wiki/?page=48
- https://www.tutusec.com/page/15?orderby=views
