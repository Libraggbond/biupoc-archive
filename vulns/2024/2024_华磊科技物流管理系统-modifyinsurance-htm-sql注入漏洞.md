---
title: 华磊科技物流管理系统 modifyInsurance.htm SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 华磊科技物流管理系统
published: '2024-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cKhqNquCW65gkRfYynLsj1XTcvy1c3JA_9XrAzuU8GDtvbRD7ewgSOVeo-kqiqK1t6FzqfsPDuXUIF2ZQEmcrcG_B1WzI78XClCdQXzl2HfKy5iOx63e844hHPI9
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8D%8E%E7%A3%8A%E7%A7%91%E6%8A%80%E7%89%A9%E6%B5%81/%E5%8D%8E%E7%A3%8A%E7%A7%91%E6%8A%80%E7%89%A9%E6%B5%81modifyInsurance%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2022-3941.html
- https://github.com/zan8in/wy876-POC/blob/main/%E5%8D%8E%E7%A3%8A%E7%A7%91%E6%8A%80%E7%89%A9%E6%B5%81/%E5%8D%8E%E7%A3%8A%E7%A7%91%E6%8A%80%E7%89%A9%E6%B5%81modifyInsurance%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://rivers.chaitin.cn/blog/cqj64h90lnedo7thptng
- https://www.lmboke.com/archives/800-chang-yong-lou-dong-poc-exp
- https://github.com/Nriver/wy876-POC
- https://download.csdn.net/blog/column/10118303/140131883
- https://github.com/ibaiw/2024Hvv/blob/main/README.md
- https://gitee.com/yutons/POC/blob/main/%E5%8D%8E%E7%A3%8A%E7%A7%91%E6%8A%80%E7%89%A9%E6%B5%81modifyInsurance%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 华磊科技物流管理系统 modifyInsurance.htm SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cKhqNquCW65gkRfYynLsj1XTcvy1c3JA_9XrAzuU8GDtvbRD7ewgSOVeo-kqiqK1t6FzqfsPDuXUIF2ZQEmcrcG_B1WzI78XClCdQXzl2HfKy5iOx63e844hHPI9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：华磊科技物流管理系统
- **收录日期**：2024-08-02
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8D%8E%E7%A3%8A%E7%A7%91%E6%8A%80%E7%89%A9%E6%B5%81/%E5%8D%8E%E7%A3%8A%E7%A7%91%E6%8A%80%E7%89%A9%E6%B5%81modifyInsurance%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2022-3941.html
- https://github.com/zan8in/wy876-POC/blob/main/%E5%8D%8E%E7%A3%8A%E7%A7%91%E6%8A%80%E7%89%A9%E6%B5%81/%E5%8D%8E%E7%A3%8A%E7%A7%91%E6%8A%80%E7%89%A9%E6%B5%81modifyInsurance%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://rivers.chaitin.cn/blog/cqj64h90lnedo7thptng
- https://www.lmboke.com/archives/800-chang-yong-lou-dong-poc-exp
- https://github.com/Nriver/wy876-POC
- https://download.csdn.net/blog/column/10118303/140131883
- https://github.com/ibaiw/2024Hvv/blob/main/README.md
- https://gitee.com/yutons/POC/blob/main/%E5%8D%8E%E7%A3%8A%E7%A7%91%E6%8A%80%E7%89%A9%E6%B5%81modifyInsurance%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
