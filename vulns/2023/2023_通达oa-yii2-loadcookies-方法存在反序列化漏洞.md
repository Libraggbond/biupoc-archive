---
title: 通达OA YII2 loadCookies 方法存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 通达
product: 通达OA
published: '2023-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/h2gU2ixH-wCEwkqayv6GiWEkcmAKTWW227NaEIrfJi7PH8fg65PjLy8K4FJ1iJyf_o1Caqdd23UuMOA1Rj8ha2dpva9LGz2hT7x9RuMfWm2rGl8
references:
- http://www.bmth666.cn/2023/09/27/%E9%80%9A%E8%BE%BEOA-V11-x-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/index.html
- https://blog.csdn.net/hackzkaq/article/details/133675323
- https://rivers.chaitin.cn/blog/cq954m90lnechd244ovg
- https://github.com/izj007/wechat/blob/main/articles/%5BBeacon%20Tower%20Lab%5D-2023-8-4-%E3%80%90%E6%96%B0%E3%80%91%E9%80%9A%E8%BE%BEOA%E5%89%8D%E5%8F%B0%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90.md
- https://jiwo.org/ken/detail.php?id=3339
- https://blog.csdn.net/qq_63949216/article/details/146078794
---

# 通达OA YII2 loadCookies 方法存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h2gU2ixH-wCEwkqayv6GiWEkcmAKTWW227NaEIrfJi7PH8fg65PjLy8K4FJ1iJyf_o1Caqdd23UuMOA1Rj8ha2dpva9LGz2hT7x9RuMfWm2rGl8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：通达OA
- **收录日期**：2023-08-07
- **PoC 状态**：Not yet public

## 描述

通达OA是由北京通达信科科技有限公司研发的一款通用型OA产品，涵盖了个人事务、行政办公、流程审批、知识管理、人力资源管理、组织机构管理等企业信息化管理功能。该应用使用的yii框架存在反序列化漏洞，攻击者可以利用该漏洞上传恶意文件，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://www.bmth666.cn/2023/09/27/%E9%80%9A%E8%BE%BEOA-V11-x-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/index.html
- https://blog.csdn.net/hackzkaq/article/details/133675323
- https://rivers.chaitin.cn/blog/cq954m90lnechd244ovg
- https://github.com/izj007/wechat/blob/main/articles/%5BBeacon%20Tower%20Lab%5D-2023-8-4-%E3%80%90%E6%96%B0%E3%80%91%E9%80%9A%E8%BE%BEOA%E5%89%8D%E5%8F%B0%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90.md
- https://jiwo.org/ken/detail.php?id=3339
- https://blog.csdn.net/qq_63949216/article/details/146078794
