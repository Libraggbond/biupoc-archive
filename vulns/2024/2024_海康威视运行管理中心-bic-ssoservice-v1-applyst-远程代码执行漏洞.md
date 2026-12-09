---
title: 海康威视运行管理中心 /bic/ssoService/v1/applyST 远程代码执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 海康威视
product: 海康威视
published: '2024-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4WivDhQgqaq9JZqBO3L0_2GMiGIB4Db-BhfKNJxVoSWvA4TVv2kv5lhKnq80KJboBhC_hICLjhBxh_EqNNGczb0FTWCevWQFT2ycuvv0UDkgRsHENuIIV3sV6VYY7Dy9mOXd6wbp6mVQ5lgNyw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E8%BF%90%E8%A1%8C%E7%AE%A1%E7%90%86%E4%B8%AD%E5%BF%83applyST%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(XVE-2024-33936).md
- https://cn-sec.com/archives/3526627.html
- https://stack.chaitin.com/vuldb/detail/0467826f-4eee-4e33-9933-dd2fa609cc9f
- https://zhuanlan.zhihu.com/p/647590787
- https://news.qq.com/rain/a/20250704A0333M00
- https://blog.csdn.net/WuYSec/article/details/139622039
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HIKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20applyCT%20Fastjson%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/HIKVISION-%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-applyCT-Fastjson%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# 海康威视运行管理中心 /bic/ssoService/v1/applyST 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4WivDhQgqaq9JZqBO3L0_2GMiGIB4Db-BhfKNJxVoSWvA4TVv2kv5lhKnq80KJboBhC_hICLjhBxh_EqNNGczb0FTWCevWQFT2ycuvv0UDkgRsHENuIIV3sV6VYY7Dy9mOXd6wbp6mVQ5lgNyw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：海康威视
- **收录日期**：2024-12-13
- **PoC 状态**：Not yet public

## 描述

海康威视运行管理中心是一款功能强大的安防管理平台，广泛应用于智慧城市、智慧社区、智能交通等领域。该漏洞由于使用了低版本的fastjson库，攻击者可在未鉴权情况下通过本地链直接命令执行，从而获取服务器权限，即使服务器不出网也能被利用。此漏洞可能导致服务器被完全控制，敏感数据泄露以及业务中断等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E8%BF%90%E8%A1%8C%E7%AE%A1%E7%90%86%E4%B8%AD%E5%BF%83applyST%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(XVE-2024-33936).md
- https://cn-sec.com/archives/3526627.html
- https://stack.chaitin.com/vuldb/detail/0467826f-4eee-4e33-9933-dd2fa609cc9f
- https://zhuanlan.zhihu.com/p/647590787
- https://news.qq.com/rain/a/20250704A0333M00
- https://blog.csdn.net/WuYSec/article/details/139622039
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HIKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20applyCT%20Fastjson%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/HIKVISION-%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-applyCT-Fastjson%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
