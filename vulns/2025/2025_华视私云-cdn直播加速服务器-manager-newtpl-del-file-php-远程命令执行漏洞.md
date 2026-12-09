---
title: 华视私云-CDN直播加速服务器 /manager/newtpl/del_file.php 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 华视私云
published: '2025-01-07 15:32:39'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PsCnu3xoV4b0X3Fg1yoiY5BurMs4plqW_qknHJox-rJJu4hjonxPJi9GdHzjc65HmHcrBDIg8_aRdpk-5idmpxx-CRzcg7oZGj_zonmJh_UVNNJtWSsIM_ItDmATaT377ikkEmrZZ95oY5XAB5BCTWxShRtcgA
references:
- https://www.secevery.com/toBugInfo?id=1876537980158263298
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E5%90%8E%E5%8F%B0del_file.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E5%90%8E%E5%8F%B0del_file.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2858983.html
- https://www.ddpoc.com/DVB-2024-7282.html
- https://blog.csdn.net/qq_44905116/article/details/140326846
- https://cn-sec.com/archives/2864584.html
- https://avd.aliyun.com/detail?id=AVD-2024-5241
---

# 华视私云-CDN直播加速服务器 /manager/newtpl/del_file.php 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PsCnu3xoV4b0X3Fg1yoiY5BurMs4plqW_qknHJox-rJJu4hjonxPJi9GdHzjc65HmHcrBDIg8_aRdpk-5idmpxx-CRzcg7oZGj_zonmJh_UVNNJtWSsIM_ItDmATaT377ikkEmrZZ95oY5XAB5BCTWxShRtcgA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：华视私云
- **收录日期**：2025-01-07 15:32:39
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1876537980158263298
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E5%90%8E%E5%8F%B0del_file.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E5%90%8E%E5%8F%B0del_file.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2858983.html
- https://www.ddpoc.com/DVB-2024-7282.html
- https://blog.csdn.net/qq_44905116/article/details/140326846
- https://cn-sec.com/archives/2864584.html
- https://avd.aliyun.com/detail?id=AVD-2024-5241
