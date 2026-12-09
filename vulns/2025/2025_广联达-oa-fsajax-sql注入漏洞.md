---
title: 广联达-OA FsAjax SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 广联达
product: 广联达OA
published: '2025-02-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/155RCaR7G_qCxaczj88zhltFGN7KQrgAZu7t6Df7o8aqvwIq4n-iZW99gPzTwgxNXFUJb-St0Y3bAlcFoNg
references:
- https://xxhglzx.ayit.edu.cn/info/1019/1267.htm
- https://github.com/0day404/HV-2024-POC/blob/main/%E5%B9%BF%E8%81%94%E8%BE%BEoa%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%20.md
- https://developer.aliyun.com/article/1333017
- https://github.com/adysec/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ConfigService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- http://www.wwlib.cn/index.php/artread/artid/7637.html
- https://cn-sec.com/archives/2151519.html
- https://stack.chaitin.com/vuldb/detail/de122734-5837-4399-886a-b6fe1fd33c5c
- https://blog.csdn.net/qq_36618918/article/details/135915705
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BE-linkworks-gwgdwebservice%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-5167.html
- https://github.com/OracleNep/GlodonScan
- https://cn-sec.com/archives/3451974.html
---

# 广联达-OA FsAjax SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/155RCaR7G_qCxaczj88zhltFGN7KQrgAZu7t6Df7o8aqvwIq4n-iZW99gPzTwgxNXFUJb-St0Y3bAlcFoNg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：广联达OA
- **收录日期**：2025-02-10
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://xxhglzx.ayit.edu.cn/info/1019/1267.htm
- https://github.com/0day404/HV-2024-POC/blob/main/%E5%B9%BF%E8%81%94%E8%BE%BEoa%20sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%20.md
- https://developer.aliyun.com/article/1333017
- https://github.com/adysec/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ConfigService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- http://www.wwlib.cn/index.php/artread/artid/7637.html
- https://cn-sec.com/archives/2151519.html
- https://stack.chaitin.com/vuldb/detail/de122734-5837-4399-886a-b6fe1fd33c5c
- https://blog.csdn.net/qq_36618918/article/details/135915705
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BE-linkworks-gwgdwebservice%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-5167.html
- https://github.com/OracleNep/GlodonScan
- https://cn-sec.com/archives/3451974.html
