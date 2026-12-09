---
title: RuoYi AI /prod-api/auth/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ruoyi
product: RuoYi AI
published: '2025-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/m7lPugPHcxDu5NXXY1_N6Cj_SwzXGKSrwPHP1hGBgmPRoVB6YIBzh4lY1DLdaHru_ULDCq3xz7iT71cBM_4q3KUpEcHJ9CXNqDHa
references:
- https://stack.chaitin.com/vuldb/detail/00a2a9e3-0c2b-4705-8687-49385229a95f
- https://stack.chaitin.com/poc/detail/5042
- https://github.com/byXewl/book/blob/master/%E8%8B%A5%E4%BE%9D%E6%A1%86%E6%9E%B6.md
- https://github.com/SexyBeast233/SecBooks/blob/main/%E3%80%90%E6%96%87%E5%BA%93%E3%80%91peiqi%E6%96%87%E5%BA%93/PeiQi_Wiki/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E8%8B%A5%E4%BE%9D%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E8%8B%A5%E4%BE%9D%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE.md
- https://www.ihonker.com/thread-33318-1-1.html
---

# RuoYi AI /prod-api/auth/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/m7lPugPHcxDu5NXXY1_N6Cj_SwzXGKSrwPHP1hGBgmPRoVB6YIBzh4lY1DLdaHru_ULDCq3xz7iT71cBM_4q3KUpEcHJ9CXNqDHa) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：RuoYi AI
- **收录日期**：2025-06-06
- **PoC 状态**：Not yet public

## 描述

RuoYi AI 是一款基于 Java 的开源快速开发框架，广泛用于企业级应用开发和管理系统。该系统存在弱口令漏洞，攻击者可以通过使用默认或弱密码登录系统，进而获取系统的管理权限，导致敏感数据泄露或系统被恶意控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/00a2a9e3-0c2b-4705-8687-49385229a95f
- https://stack.chaitin.com/poc/detail/5042
- https://github.com/byXewl/book/blob/master/%E8%8B%A5%E4%BE%9D%E6%A1%86%E6%9E%B6.md
- https://github.com/SexyBeast233/SecBooks/blob/main/%E3%80%90%E6%96%87%E5%BA%93%E3%80%91peiqi%E6%96%87%E5%BA%93/PeiQi_Wiki/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E8%8B%A5%E4%BE%9D%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E8%8B%A5%E4%BE%9D%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE.md
- https://www.ihonker.com/thread-33318-1-1.html
