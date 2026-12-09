---
title: 百卓Patflow showuser.php 后台SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 百卓Patflow
published: '2025-07-14 17:07:12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r5Cs-AfHAgoNjgPLAP1uKt4RuypewTPgB4f_de8fO41QElFDLffbVgo2YbK3_e0KfUeYt6qFu26BsucN55M2y1uRpouocJJ7NFEK
references:
- https://github.com/Threekiii/Awesome-POC/blob/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E7%99%BE%E5%8D%93%20Patflow%20showuser.php%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/1590.html
- https://wiki.timlzh.com/PeiQi-Wiki/wiki/iot/%E7%99%BE%E5%8D%93/%E7%99%BE%E5%8D%93%20Patflow%20showuser.php%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://github.com/Threekiii/Awesome-POC
- https://www.saury.net/comprehensive/docs/networkdevice-poc/page/12
- https://cve.imfht.com/poc_detail/6dd8b0886638a4bcc95fde7fea8a315e92d80122
- https://mrwq.github.io/vulnerability-wiki/
---

# 百卓Patflow showuser.php 后台SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r5Cs-AfHAgoNjgPLAP1uKt4RuypewTPgB4f_de8fO41QElFDLffbVgo2YbK3_e0KfUeYt6qFu26BsucN55M2y1uRpouocJJ7NFEK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：百卓Patflow
- **收录日期**：2025-07-14 17:07:12
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Awesome-POC/blob/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E7%99%BE%E5%8D%93%20Patflow%20showuser.php%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/1590.html
- https://wiki.timlzh.com/PeiQi-Wiki/wiki/iot/%E7%99%BE%E5%8D%93/%E7%99%BE%E5%8D%93%20Patflow%20showuser.php%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://github.com/Threekiii/Awesome-POC
- https://www.saury.net/comprehensive/docs/networkdevice-poc/page/12
- https://cve.imfht.com/poc_detail/6dd8b0886638a4bcc95fde7fea8a315e92d80122
- https://mrwq.github.io/vulnerability-wiki/
