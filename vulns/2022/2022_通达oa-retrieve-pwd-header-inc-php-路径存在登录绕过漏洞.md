---
title: 通达OA /retrieve_pwd/header.inc.php 路径存在登录绕过漏洞
cve: ''
severity: 高危
type: 逻辑漏洞
vendor: 通达
product: 通达OA
published: '2022-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LmcqhH5rXVabCRBRKysf-yTU5E2y9UNQZHDidnF5A01j6XXOyiBsBmw62BC4GgRY_wAj26D0sJXTE_DhgHdkmRsbOOdkwiUgNSbpTlFQBfwVVSiAcrsWGo6N-MdcOpg
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20header%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xiayu729100940/article/details/135137972
- https://juejin.cn/post/7317844669228351523
- https://github.com/MY0723/2022-Hvv-POC/blob/main/%E9%80%9A%E8%BE%BEOA%E7%99%BB%E5%BD%95%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87.md
- https://avd.aliyun.com/detail?id=AVD-2022-1410571
- https://bbs.decoyit.com/thread-219-1-1.html
- https://comate.baidu.com/zh/page/23coa86weoh
- https://l3yx.github.io/2020/04/27/%E9%80%9A%E8%BE%BEOA-%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E7%99%BB%E5%BD%95%E6%BC%8F%E6%B4%9E/
---

# 通达OA /retrieve_pwd/header.inc.php 路径存在登录绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LmcqhH5rXVabCRBRKysf-yTU5E2y9UNQZHDidnF5A01j6XXOyiBsBmw62BC4GgRY_wAj26D0sJXTE_DhgHdkmRsbOOdkwiUgNSbpTlFQBfwVVSiAcrsWGo6N-MdcOpg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：逻辑漏洞
- **影响产品**：通达OA
- **收录日期**：2022-09-02
- **PoC 状态**：Not yet public

## 描述

鉴权绕过漏洞是指攻击者通过某些手段绕过系统的正常权限验证机制，获取未授权的访问或执行权限。这种漏洞通常存在于身份验证、授权检查、权限控制等环节的不足或缺陷中，使得未经授权的用户能够访问或操作敏感数据、执行关键操作，甚至获取系统控制权。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20header%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xiayu729100940/article/details/135137972
- https://juejin.cn/post/7317844669228351523
- https://github.com/MY0723/2022-Hvv-POC/blob/main/%E9%80%9A%E8%BE%BEOA%E7%99%BB%E5%BD%95%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87.md
- https://avd.aliyun.com/detail?id=AVD-2022-1410571
- https://bbs.decoyit.com/thread-219-1-1.html
- https://comate.baidu.com/zh/page/23coa86weoh
- https://l3yx.github.io/2020/04/27/%E9%80%9A%E8%BE%BEOA-%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E7%99%BB%E5%BD%95%E6%BC%8F%E6%B4%9E/
