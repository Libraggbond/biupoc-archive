---
title: 辰信领创辰信景云终端安全管理系统 /api/user/login SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 辰信领创辰信景云
published: '2023-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LyQuM2n884zHRODj_cmS_TgbzIERbDD_nPYBpzexPDJumIVPIdvueGixfeP-Y023xUrfkTo1JOIgLawWdQbOZ2wDTMyF6uRWTxiCkxVowVVGNEX8Xp46pJmbmXUu2ak89yTjmAB60kb151c
references:
- https://www.cnblogs.com/pursue-security/p/17665616.html
- https://stack.chaitin.com/vuldb/detail/b0fe34a3-26a2-430c-8858-ee2daf78f4e0
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E8%BE%B0%E4%BF%A1%E9%A2%86%E5%88%9B-%E8%BE%B0%E4%BF%A1%E6%99%AF%E4%BA%91%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-login-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/webapp/%E8%BE%B0%E4%BF%A1%E9%A2%86%E5%88%9B/%E8%BE%B0%E4%BF%A1%E9%A2%86%E5%88%9B%20%E8%BE%B0%E4%BF%A1%E6%99%AF%E4%BA%91%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20login%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2023-4873.html
- https://cn-sec.com/archives/1959147.html
- https://zone.ci/aliyun/ali_highrisk/303471.html
- http://www.sxxdckj.com/cms/a/bei-jing-chen-xin-ling-chuang-xin-xi-ji-shu-you-xian-gong-si-chen-xin-jing-yun-zhong-duan-an-quan-guan-li-xi-tong-cun-zai-SQL-zhu-ru-lou-dong.html
---

# 辰信领创辰信景云终端安全管理系统 /api/user/login SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LyQuM2n884zHRODj_cmS_TgbzIERbDD_nPYBpzexPDJumIVPIdvueGixfeP-Y023xUrfkTo1JOIgLawWdQbOZ2wDTMyF6uRWTxiCkxVowVVGNEX8Xp46pJmbmXUu2ak89yTjmAB60kb151c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：辰信领创辰信景云
- **收录日期**：2023-08-11
- **PoC 状态**：Not yet public

## 描述

辰信领创辰信景云终端安全管理系统 /api/user/login 接口存在SQL注入漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17665616.html
- https://stack.chaitin.com/vuldb/detail/b0fe34a3-26a2-430c-8858-ee2daf78f4e0
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E8%BE%B0%E4%BF%A1%E9%A2%86%E5%88%9B-%E8%BE%B0%E4%BF%A1%E6%99%AF%E4%BA%91%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-login-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/webapp/%E8%BE%B0%E4%BF%A1%E9%A2%86%E5%88%9B/%E8%BE%B0%E4%BF%A1%E9%A2%86%E5%88%9B%20%E8%BE%B0%E4%BF%A1%E6%99%AF%E4%BA%91%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20login%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2023-4873.html
- https://cn-sec.com/archives/1959147.html
- https://zone.ci/aliyun/ali_highrisk/303471.html
- http://www.sxxdckj.com/cms/a/bei-jing-chen-xin-ling-chuang-xin-xi-ji-shu-you-xian-gong-si-chen-xin-jing-yun-zhong-duan-an-quan-guan-li-xi-tong-cun-zai-SQL-zhu-ru-lou-dong.html
