---
title: Jeecgboot /jmreport/save远程代码执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: jeecg
product: Jeecgboot
published: '2025-09-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tJrrlgSeQM7JzpWU2mznMgBmSHxE0kYCnP_LDPySp1FFFa0FvgzIAU7jdYWwtaAfoJE9U0HDvG8OoTcOYVtK6Cfb_QGrXqWWNZr4
references:
- https://github.com/jeecgboot/JeecgBoot/issues/7014
- https://www.cnblogs.com/CVE-Lemon/p/18392679
- https://fuping.site/2024/08/10/Jmreport-Auth-Bypass-Mitigation/
- https://ilikeoyt.github.io/2024/08/13/jeecgboot-%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87-AviatorScript%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://cn-sec.com/archives/3245442.html
- https://github.com/adysec/POC/blob/main/wpoc/JeecgBoot/JeecgBoot%E7%B3%BB%E7%BB%9FAviatorScript%E8%A1%A8%E8%BE%BE%E5%BC%8F%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/jeecgboot/JimuReport/issues/2848
- https://blog.csdn.net/css33/article/details/150103269
- https://whoopsunix.com/docs/java/Expression/Aviator/
- https://zhuanlan.zhihu.com/p/1888282077968958078
---

# Jeecgboot /jmreport/save远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tJrrlgSeQM7JzpWU2mznMgBmSHxE0kYCnP_LDPySp1FFFa0FvgzIAU7jdYWwtaAfoJE9U0HDvG8OoTcOYVtK6Cfb_QGrXqWWNZr4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Jeecgboot
- **收录日期**：2025-09-03
- **PoC 状态**：Not yet public

## 描述

Jeecgboot 存在命令执行漏洞， 攻击者可以执行任意命令以获取服务器敏感信息以及权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/jeecgboot/JeecgBoot/issues/7014
- https://www.cnblogs.com/CVE-Lemon/p/18392679
- https://fuping.site/2024/08/10/Jmreport-Auth-Bypass-Mitigation/
- https://ilikeoyt.github.io/2024/08/13/jeecgboot-%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87-AviatorScript%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://cn-sec.com/archives/3245442.html
- https://github.com/adysec/POC/blob/main/wpoc/JeecgBoot/JeecgBoot%E7%B3%BB%E7%BB%9FAviatorScript%E8%A1%A8%E8%BE%BE%E5%BC%8F%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/jeecgboot/JimuReport/issues/2848
- https://blog.csdn.net/css33/article/details/150103269
- https://whoopsunix.com/docs/java/Expression/Aviator/
- https://zhuanlan.zhihu.com/p/1888282077968958078
