---
title: 泛微OA E-Cology QRcodeBuildAction SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微OA
published: '2024-11-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8QAysKkdEyQeXLQCva25u_fcHS_ofsOGAhrs8BPewV9A8Jio5wB7ylug-6LIchbMAhtcEnwaiBYK84afXaACc3V_KaadFZE6w02qoF0r
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology9%E5%B9%B3%E5%8F%B0QRcodeBuildAction%E5%AD%98%E5%9C%A8%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E5%AF%BC%E8%87%B4SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/54070
- https://bbs.chaitin.cn/topic/629
- https://www.ddpoc.com/DVB-2024-7651.html
- https://zhuanlan.zhihu.com/p/625931869
- https://www.aliyun.com/product/news/15034
- https://www.aqtd.com/nd.jsp?id=7739
- https://blog.csdn.net/qq_50854662/article/details/129661544
- https://www.ctfiot.com/83778.html
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=3763
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-07886
- https://download.sangfor.com.cn/d2da6043e3ae4a1bb69f0f5d8d2e73b0.pdf
- https://www.weaver.com.cn/cs/security/edm20230821_kdielfrovkewpiiuyrtewtw.html
- https://blog.51cto.com/u_12364708/11337568
---

# 泛微OA E-Cology QRcodeBuildAction SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8QAysKkdEyQeXLQCva25u_fcHS_ofsOGAhrs8BPewV9A8Jio5wB7ylug-6LIchbMAhtcEnwaiBYK84afXaACc3V_KaadFZE6w02qoF0r) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微OA
- **收录日期**：2024-11-05
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology9%E5%B9%B3%E5%8F%B0QRcodeBuildAction%E5%AD%98%E5%9C%A8%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E5%AF%BC%E8%87%B4SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/54070
- https://bbs.chaitin.cn/topic/629
- https://www.ddpoc.com/DVB-2024-7651.html
- https://zhuanlan.zhihu.com/p/625931869
- https://www.aliyun.com/product/news/15034
- https://www.aqtd.com/nd.jsp?id=7739
- https://blog.csdn.net/qq_50854662/article/details/129661544
- https://www.ctfiot.com/83778.html
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=3763
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-07886
- https://download.sangfor.com.cn/d2da6043e3ae4a1bb69f0f5d8d2e73b0.pdf
- https://www.weaver.com.cn/cs/security/edm20230821_kdielfrovkewpiiuyrtewtw.html
- https://blog.51cto.com/u_12364708/11337568
