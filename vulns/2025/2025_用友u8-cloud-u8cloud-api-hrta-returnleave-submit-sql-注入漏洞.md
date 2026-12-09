---
title: 用友U8 Cloud /u8cloud/api/hrta/returnleave/submit SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,HW-2025,AI
vendor: 用友
product: 用友U8 Cloud
published: '2025-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W9G5UjJGz0HYP1COFM3bLIzNYuCiz9ksxHj0xvrNfEY4-DNHWGMQvdMHUF5mT0eNwy27aDQOJr_wi9uQszK2mOmkUbUp00h8RQGO7kSl7J_L8qG5C_vaXQlbJA
references:
- https://www.zhujib.com/bai-du-yun-fang-hu-4-yue-gui-ze-ku-zai-sheng-ji-xin-zeng-40-tiao-gui-ze-jing-zhun.html
- https://blog.csdn.net/wan___she__pi/article/details/138067455
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://cn-sec.com/archives/2676212.html
- https://www.ihonker.com/thread-32826-1-1.html
---

# 用友U8 Cloud /u8cloud/api/hrta/returnleave/submit SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W9G5UjJGz0HYP1COFM3bLIzNYuCiz9ksxHj0xvrNfEY4-DNHWGMQvdMHUF5mT0eNwy27aDQOJr_wi9uQszK2mOmkUbUp00h8RQGO7kSl7J_L8qG5C_vaXQlbJA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2025,AI
- **影响产品**：用友U8 Cloud
- **收录日期**：2025-07-10
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud是一款企业级云端管理软件，提供全面的企业管理解决方案。该漏洞存在于U8Cloud的 /u8cloud/api/hrta/returnleave/submit 接口中，攻击者可以通过构造恶意的 JSON 请求数据实现 SQL 注入攻击，可能导致敏感信息泄露或数据库被篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zhujib.com/bai-du-yun-fang-hu-4-yue-gui-ze-ku-zai-sheng-ji-xin-zeng-40-tiao-gui-ze-jing-zhun.html
- https://blog.csdn.net/wan___she__pi/article/details/138067455
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://cn-sec.com/archives/2676212.html
- https://www.ihonker.com/thread-32826-1-1.html
