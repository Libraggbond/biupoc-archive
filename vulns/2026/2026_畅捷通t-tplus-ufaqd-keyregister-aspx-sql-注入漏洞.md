---
title: 畅捷通T+ /tplus/UFAQD/KeyRegister.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 畅捷通
published: '2026-02-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nP3eZBSRkLdCzXnZk7rJSp0XAs-lr-YUZSinZao-Pf6tyi0cYL16cgXrwR2Jfw7L8Mj-qP_lRW9BV6m0_54evnNHbs-_i2svQVW2JdQUffif7DdeDw
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E7%95%85%E6%8D%B7%E9%80%9ATPlus-keyEdit.aspx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18190505
- https://avd.aliyun.com/detail?id=AVD-2024-5653
- https://blog.csdn.net/qq_36618918/article/details/138730395
- https://bbs.chaitin.cn/topic/506
- https://blog.nsfocus.net/t-sql/
- https://www.secrss.com/articles/55577
- https://cn-sec.com/archives/2734258.html
- https://netc.shcmusic.edu.cn/2024/0522/c1811a54193/pagem.htm
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%95%85%E6%8D%B7%E9%80%9ATPlus-KeyInfoList.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7022.html
- https://cn-sec.com/archives/2718186.html
- https://www.cnblogs.com/0day-li/p/19007070
---

# 畅捷通T+ /tplus/UFAQD/KeyRegister.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nP3eZBSRkLdCzXnZk7rJSp0XAs-lr-YUZSinZao-Pf6tyi0cYL16cgXrwR2Jfw7L8Mj-qP_lRW9BV6m0_54evnNHbs-_i2svQVW2JdQUffif7DdeDw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：畅捷通
- **收录日期**：2026-02-25
- **PoC 状态**：Not yet public

## 描述

“畅捷通T+”是一款基于互联网时代的企业管理软件，主要针对中小型工贸和商贸企业。该漏洞存在于/tplus/UFAQD/KeyRegister.aspx接口中，攻击者可以通过构造恶意的SQL语句，利用该漏洞实现数据库操作，可能导致敏感数据泄露、数据篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E7%95%85%E6%8D%B7%E9%80%9ATPlus-keyEdit.aspx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18190505
- https://avd.aliyun.com/detail?id=AVD-2024-5653
- https://blog.csdn.net/qq_36618918/article/details/138730395
- https://bbs.chaitin.cn/topic/506
- https://blog.nsfocus.net/t-sql/
- https://www.secrss.com/articles/55577
- https://cn-sec.com/archives/2734258.html
- https://netc.shcmusic.edu.cn/2024/0522/c1811a54193/pagem.htm
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%95%85%E6%8D%B7%E9%80%9ATPlus-KeyInfoList.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7022.html
- https://cn-sec.com/archives/2718186.html
- https://www.cnblogs.com/0day-li/p/19007070
