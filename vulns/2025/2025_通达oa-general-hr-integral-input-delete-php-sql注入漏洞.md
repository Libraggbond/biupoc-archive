---
title: 通达OA /general/hr/integral/input/delete.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 通达
product: 通达OA
published: '2025-02-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7nYov-3YBn95I2Dh7IIichmH37RqkfJ4GDPH-urhWhpxp1rj2X2wECJgvFWjtIsLmuApmddjlGkuWemONViBBbHqUTx0SHY1Y6C2a4nsJ3rmaaip4w
references:
- https://avd.aliyun.com/detail?id=AVD-2023-5030
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%B1%B1%E6%B5%B7%E4%B9%8B%E5%85%B3%5D-2023-11-13-%E9%80%9A%E8%BE%BEOA%202017%E5%A4%9A%E4%B8%AAdelete%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9EPOC%E5%90%88%E9%9B%86.md
- https://peiqi.wgpsec.org/wiki/oa/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20v11.7%20delete_cascade.php%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5.html
- https://vuldb.com/?id.240913
- https://www.venustech.com.cn/new_type/aqtg/20230920/26265.html
- https://avd.aliyun.com/detail?id=AVD-2023-5682
- https://stack.chaitin.com/vuldb/detail/25a288cf-a614-4d5b-9b4f-19f90a770525
- https://vuldb.com/?id.248245
- https://github.com/luck-ying/Library-POC/blob/master/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA2017_RELATIVES_ID_%E5%90%8E%E5%8F%B0sql%E6%B3%A8%E5%85%A5.py
- https://stack.chaitin.com/vuldb/detail/0ab7759a-cd21-4221-988c-8c12c76e4a92
---

# 通达OA /general/hr/integral/input/delete.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7nYov-3YBn95I2Dh7IIichmH37RqkfJ4GDPH-urhWhpxp1rj2X2wECJgvFWjtIsLmuApmddjlGkuWemONViBBbHqUTx0SHY1Y6C2a4nsJ3rmaaip4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：通达OA
- **收录日期**：2025-02-07
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2023-5030
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%B1%B1%E6%B5%B7%E4%B9%8B%E5%85%B3%5D-2023-11-13-%E9%80%9A%E8%BE%BEOA%202017%E5%A4%9A%E4%B8%AAdelete%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9EPOC%E5%90%88%E9%9B%86.md
- https://peiqi.wgpsec.org/wiki/oa/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20v11.7%20delete_cascade.php%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5.html
- https://vuldb.com/?id.240913
- https://www.venustech.com.cn/new_type/aqtg/20230920/26265.html
- https://avd.aliyun.com/detail?id=AVD-2023-5682
- https://stack.chaitin.com/vuldb/detail/25a288cf-a614-4d5b-9b4f-19f90a770525
- https://vuldb.com/?id.248245
- https://github.com/luck-ying/Library-POC/blob/master/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA2017_RELATIVES_ID_%E5%90%8E%E5%8F%B0sql%E6%B3%A8%E5%85%A5.py
- https://stack.chaitin.com/vuldb/detail/0ab7759a-cd21-4221-988c-8c12c76e4a92
