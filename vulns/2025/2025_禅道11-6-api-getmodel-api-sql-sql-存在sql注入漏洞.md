---
title: 禅道11.6 api-getModel-api-sql-sql 存在SQL注入漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证,SQL注入
vendor: 禅道
product: 禅道11.6
published: '2025-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uFj6BiSlak19qYYASATznvbJDfcxtxXpzO9URegkf_tp4F5lRpgaw7uqTLuFE_HnObP_4T6mce6uNZnO9esFPwUm-_jd8ls_i64AgsP-
references:
- https://peiqi.wgpsec.org/wiki/cms/%E7%A6%85%E9%81%93/%E7%A6%85%E9%81%93%2011.6%20api-getModel-api-sql-sql%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://zhuanlan.zhihu.com/p/621711645
- http://wwlib.cn/index.php/artread/artid/9323.html
- https://stack.chaitin.com/poc/detail/4552
- https://hackeyes.github.io/2021/04/09/%E7%A6%85%E9%81%9311.6SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%A6%85%E9%81%93/%E7%A6%85%E9%81%93%2011.6%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/%E7%A6%85%E9%81%93/%E7%A6%85%E9%81%9311.6%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5/
- https://blog.takake.com/posts/8399/
- https://www.cnblogs.com/Xor0ne/articles/13370706.html
- https://www.cnblogs.com/liliyuanshangcao/p/13285111.html
---

# 禅道11.6 api-getModel-api-sql-sql 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uFj6BiSlak19qYYASATznvbJDfcxtxXpzO9URegkf_tp4F5lRpgaw7uqTLuFE_HnObP_4T6mce6uNZnO9esFPwUm-_jd8ls_i64AgsP-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证,SQL注入
- **影响产品**：禅道11.6
- **收录日期**：2025-09-01
- **PoC 状态**：Not yet public

## 描述

禅道11.6 api-getModel-api-sql-sql 存在SQL注入漏洞，攻击者可以利用该漏洞获取数据库敏感信息，进而控制整个系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://peiqi.wgpsec.org/wiki/cms/%E7%A6%85%E9%81%93/%E7%A6%85%E9%81%93%2011.6%20api-getModel-api-sql-sql%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://zhuanlan.zhihu.com/p/621711645
- http://wwlib.cn/index.php/artread/artid/9323.html
- https://stack.chaitin.com/poc/detail/4552
- https://hackeyes.github.io/2021/04/09/%E7%A6%85%E9%81%9311.6SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%A6%85%E9%81%93/%E7%A6%85%E9%81%93%2011.6%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/%E7%A6%85%E9%81%93/%E7%A6%85%E9%81%9311.6%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5/
- https://blog.takake.com/posts/8399/
- https://www.cnblogs.com/Xor0ne/articles/13370706.html
- https://www.cnblogs.com/liliyuanshangcao/p/13285111.html
